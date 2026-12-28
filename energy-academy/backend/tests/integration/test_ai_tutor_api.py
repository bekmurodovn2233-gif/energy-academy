"""Integration tests for /api/v1/ai-tutor backed by real PostgreSQL eea_test."""

from __future__ import annotations

from datetime import datetime
from uuid import uuid4

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_ai_tutor_requires_auth(client: AsyncClient) -> None:
    """Unauthenticated requests to /api/v1/ai-tutor endpoints return 401."""
    assert (await client.get("/api/v1/ai-tutor/conversations")).status_code == 401
    assert (
        await client.post(
            "/api/v1/ai-tutor/chat",
            json={"message": "Hello", "lang": "uz", "topic_module": "general"},
        )
    ).status_code == 401


@pytest.mark.asyncio
async def test_ai_tutor_chat_auto_creates_and_persists_turns(
    client: AsyncClient,
    student_headers: dict[str, str],
) -> None:
    """POST /chat without conversation_id auto-creates a conversation and persists both messages."""
    res1 = await client.post(
        "/api/v1/ai-tutor/chat",
        json={
            "message": "P=100 kW, U=0.4 kV, cos=0.80 liniya tokini hisoblang",
            "lang": "uz",
            "topic_module": "electrical",
        },
        headers=student_headers,
    )
    assert res1.status_code == 200
    data1 = res1.json()
    conv_id = data1["conversation_id"]
    assert data1["engine_mode"] == "deterministic"
    assert isinstance(data1["reply"], str) and len(data1["reply"]) > 20
    assert data1["reply"] == data1["assistant_message"]["content"]
    assert data1["user_message"]["role"] == "user"
    assert data1["assistant_message"]["role"] == "assistant"
    assert "180.42" in data1["assistant_message"]["content"]
    assert len(data1["formulas_used"]) >= 2
    assert len(data1["suggested_followups"]) == 3

    # Continue existing conversation in Russian
    res2 = await client.post(
        "/api/v1/ai-tutor/chat",
        json={
            "conversation_id": conv_id,
            "message": "Объясните потери в трансформаторе 110/10 кВ",
            "lang": "ru",
            "topic_module": "electrical",
        },
        headers=student_headers,
    )
    assert res2.status_code == 200
    data2 = res2.json()
    assert data2["conversation_id"] == conv_id
    assert "трансформатор" in data2["assistant_message"]["content"].lower()

    # Fetch conversation detail and verify all 4 persisted messages in order
    res_detail = await client.get(
        f"/api/v1/ai-tutor/conversations/{conv_id}",
        headers=student_headers,
    )
    assert res_detail.status_code == 200
    detail = res_detail.json()
    assert detail["id"] == conv_id
    assert detail["topic_module"] == "electrical"
    assert len(detail["messages"]) == 4
    assert [m["role"] for m in detail["messages"]] == ["user", "assistant", "user", "assistant"]
    timestamps = [datetime.fromisoformat(m["created_at"]) for m in detail["messages"]]
    assert timestamps == sorted(timestamps)
    assert all(timestamps[i] < timestamps[i + 1] for i in range(len(timestamps) - 1))


@pytest.mark.asyncio
async def test_ai_tutor_conversation_crud_and_user_isolation(
    client: AsyncClient,
    student_headers: dict[str, str],
    engineer_headers: dict[str, str],
) -> None:
    """Create, list, filter, delete conversations and enforce strict user ownership."""
    res_create = await client.post(
        "/api/v1/ai-tutor/conversations",
        json={"topic_module": "thermal", "title": "Rankine Study"},
        headers=student_headers,
    )
    assert res_create.status_code == 201
    conv_id = res_create.json()["id"]
    assert res_create.json()["title"] == "Rankine Study"

    # List with filter
    res_list = await client.get(
        "/api/v1/ai-tutor/conversations",
        params={"topic_module": "thermal"},
        headers=student_headers,
    )
    assert res_list.status_code == 200
    assert res_list.json()["total"] == 1

    # User B cannot access, chat in, or delete User A's conversation
    assert (
        await client.get(f"/api/v1/ai-tutor/conversations/{conv_id}", headers=engineer_headers)
    ).status_code == 404
    assert (
        await client.post(
            "/api/v1/ai-tutor/chat",
            json={
                "conversation_id": conv_id,
                "message": "Hijack attempt",
                "lang": "en",
                "topic_module": "thermal",
            },
            headers=engineer_headers,
        )
    ).status_code == 404
    assert (
        await client.delete(f"/api/v1/ai-tutor/conversations/{conv_id}", headers=engineer_headers)
    ).status_code == 404

    # Owner deletes conversation
    res_del = await client.delete(
        f"/api/v1/ai-tutor/conversations/{conv_id}",
        headers=student_headers,
    )
    assert res_del.status_code == 204
    assert (
        await client.get(f"/api/v1/ai-tutor/conversations/{conv_id}", headers=student_headers)
    ).status_code == 404

    # Deleting non-existent conversation returns 404
    assert (
        await client.delete(f"/api/v1/ai-tutor/conversations/{uuid4()}", headers=student_headers)
    ).status_code == 404


@pytest.mark.asyncio
async def test_ai_tutor_conversation_lang_and_whitespace_validation(
    client: AsyncClient,
    student_headers: dict[str, str],
) -> None:
    """POST /conversations accepts optional lang, and whitespace-only chat message returns 422."""
    res_conv = await client.post(
        "/api/v1/ai-tutor/conversations",
        json={"topic_module": "solar", "title": "Solar UZ", "lang": "uz"},
        headers=student_headers,
    )
    assert res_conv.status_code == 201
    assert res_conv.json()["topic_module"] == "solar"

    res_blank = await client.post(
        "/api/v1/ai-tutor/chat",
        json={"message": "    ", "lang": "en", "topic_module": "general"},
        headers=student_headers,
    )
    assert res_blank.status_code == 422


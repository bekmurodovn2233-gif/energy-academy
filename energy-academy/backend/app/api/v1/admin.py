"""Founder / Admin Analytics & User Management endpoints (/api/v1/admin).

Strictly guarded by RBAC: only users with role == 'admin' (Founder) may access.
"""

from __future__ import annotations

import csv
import io
import pathlib
from datetime import datetime, timedelta, timezone
from typing import Literal
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from sqlalchemy import func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_db, require_roles
from app.core.security import hash_password
from app.db.open_books_catalog import OPEN_ACCESS_BOOKS_CATALOG
from app.models.core import (
    AIConversation,
    CalculationHistory,
    Certificate,
    Course,
    SupportTicket,
    LabSession,
    Lesson,
    User,
    UserProgress,
)
from app.schemas.admin import (
    AdminActionResponse,
    AdminOverviewResponse,
    AdminResetPasswordRequest,
    AdminUserListResponse,
    AdminUserRow,
    AdminUserStatusUpdate,
    CourseCompletionStat,
)

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(require_roles("admin"))],
)

_STORAGE_ROOT = pathlib.Path(__file__).resolve().parents[3]


def _classify_activity(last_seen_at: datetime | None, now: datetime) -> Literal["online", "active", "inactive"]:
    if last_seen_at is None:
        return "inactive"
    dt = last_seen_at if last_seen_at.tzinfo else last_seen_at.replace(tzinfo=timezone.utc)
    delta = now - dt
    if delta <= timedelta(minutes=15):
        return "online"
    if delta <= timedelta(days=7):
        return "active"
    return "inactive"


@router.get("/overview", response_model=AdminOverviewResponse)
async def get_admin_overview(db: AsyncSession = Depends(get_db)) -> AdminOverviewResponse:
    """Return Founder-only platform metrics: active/inactive users, course passes, lab & AI usage."""
    now = datetime.now(timezone.utc)
    cutoff_15m = now - timedelta(minutes=15)
    cutoff_24h = now - timedelta(hours=24)
    cutoff_7d = now - timedelta(days=7)

    users = (await db.execute(select(User))).scalars().all()
    total_users = len(users)
    students_count = sum(1 for u in users if u.role == "student")
    engineers_count = sum(1 for u in users if u.role == "engineer")
    admins_count = sum(1 for u in users if u.role == "admin")
    disabled_users_count = sum(1 for u in users if not u.is_active)

    online_now = 0
    active_24h = 0
    active_7d = 0
    for u in users:
        ts = u.last_seen_at or u.last_login_at
        if ts is None:
            continue
        ts_utc = ts if ts.tzinfo else ts.replace(tzinfo=timezone.utc)
        if ts_utc >= cutoff_15m:
            online_now += 1
        if ts_utc >= cutoff_24h:
            active_24h += 1
        if ts_utc >= cutoff_7d:
            active_7d += 1
    inactive_users = max(0, total_users - active_7d)

    total_lessons_completed = (
        await db.execute(
            select(func.count(UserProgress.id)).where(UserProgress.completed.is_(True))
        )
    ).scalar_one()
    total_calculations = (await db.execute(select(func.count(CalculationHistory.id)))).scalar_one()
    total_lab_sessions = (await db.execute(select(func.count(LabSession.id)))).scalar_one()
    total_ai_conversations = (await db.execute(select(func.count(AIConversation.id)))).scalar_one()

    # Course pass/start breakdown
    courses = (await db.execute(select(Course).order_by(Course.order_index))).scalars().all()
    lesson_rows = (await db.execute(select(Lesson.id, Lesson.course_id))).all()
    course_lesson_map: dict[UUID, set[UUID]] = {}
    for l_id, c_id in lesson_rows:
        course_lesson_map.setdefault(c_id, set()).add(l_id)

    prog_rows = (
        await db.execute(
            select(UserProgress.user_id, UserProgress.lesson_id, UserProgress.completed)
        )
    ).all()
    user_completed_lessons: dict[UUID, set[UUID]] = {}
    user_started_lessons: dict[UUID, set[UUID]] = {}
    for u_id, l_id, comp in prog_rows:
        user_started_lessons.setdefault(u_id, set()).add(l_id)
        if comp:
            user_completed_lessons.setdefault(u_id, set()).add(l_id)

    course_stats: list[CourseCompletionStat] = []
    for c in courses:
        c_lessons = course_lesson_map.get(c.id, set())
        total_l = len(c_lessons)
        started = sum(1 for ls in user_started_lessons.values() if ls & c_lessons)
        passed = (
            sum(1 for ls in user_completed_lessons.values() if total_l > 0 and c_lessons.issubset(ls))
        )
        title_uz = (c.title_i18n or {}).get("uz", c.slug)
        course_stats.append(
            CourseCompletionStat(
                course_slug=c.slug,
                module_type=c.module_type,
                title_uz=title_uz,
                total_lessons=total_l,
                users_started=started,
                users_passed=passed,
            )
        )

    downloaded_books = sum(
        1 for b in OPEN_ACCESS_BOOKS_CATALOG if (_STORAGE_ROOT / b["local_path"]).exists()
    )

    return AdminOverviewResponse(
        total_users=total_users,
        students_count=students_count,
        engineers_count=engineers_count,
        admins_count=admins_count,
        online_now_count=online_now,
        active_24h_count=active_24h,
        active_7d_count=active_7d,
        inactive_users_count=inactive_users,
        disabled_users_count=disabled_users_count,
        total_lessons_completed=int(total_lessons_completed or 0),
        total_calculations=int(total_calculations or 0),
        total_lab_sessions=int(total_lab_sessions or 0),
        total_ai_conversations=int(total_ai_conversations or 0),
        open_books_total=len(OPEN_ACCESS_BOOKS_CATALOG),
        open_books_downloaded=downloaded_books,
        course_stats=course_stats,
        generated_at=now,
    )


@router.get("/users", response_model=AdminUserListResponse)
async def list_admin_users(
    q: str = Query(default="", max_length=120),
    status_filter: Literal["all", "online", "active", "inactive"] = Query(default="all"),
    role_filter: Literal["all", "student", "engineer", "admin"] = Query(default="all"),
    db: AsyncSession = Depends(get_db),
) -> AdminUserListResponse:
    """List registered users with live activity status and learning completion counts."""
    now = datetime.now(timezone.utc)
    stmt = select(User).order_by(User.created_at.desc())
    if role_filter != "all":
        stmt = stmt.where(User.role == role_filter)
    if q.strip():
        like = f"%{q.strip()}%"
        stmt = stmt.where(
            or_(User.username.ilike(like), User.full_name.ilike(like), User.email.ilike(like))
        )
    users = (await db.execute(stmt)).scalars().all()

    # Pre-aggregate progress, calculations, lab sessions
    lesson_rows = (await db.execute(select(Lesson.id, Lesson.course_id))).all()
    course_lesson_map: dict[UUID, set[UUID]] = {}
    for l_id, c_id in lesson_rows:
        course_lesson_map.setdefault(c_id, set()).add(l_id)

    prog_rows = (
        await db.execute(
            select(UserProgress.user_id, UserProgress.lesson_id).where(
                UserProgress.completed.is_(True)
            )
        )
    ).all()
    completed_by_user: dict[UUID, set[UUID]] = {}
    for u_id, l_id in prog_rows:
        completed_by_user.setdefault(u_id, set()).add(l_id)

    calc_counts = dict(
        (
            await db.execute(
                select(CalculationHistory.user_id, func.count(CalculationHistory.id)).group_by(
                    CalculationHistory.user_id
                )
            )
        ).all()
    )
    lab_counts = dict(
        (
            await db.execute(
                select(LabSession.user_id, func.count(LabSession.id)).group_by(LabSession.user_id)
            )
        ).all()
    )

    items: list[AdminUserRow] = []
    for u in users:
        act = _classify_activity(u.last_seen_at or u.last_login_at, now)
        if status_filter != "all" and act != status_filter:
            continue
        u_done = completed_by_user.get(u.id, set())
        courses_passed = sum(
            1 for c_lessons in course_lesson_map.values() if c_lessons and c_lessons.issubset(u_done)
        )
        items.append(
            AdminUserRow(
                id=u.id,
                username=u.username,
                email=u.email,
                full_name=u.full_name,
                role=u.role,  # type: ignore[arg-type]
                preferred_lang=u.preferred_lang,
                is_active=u.is_active,
                activity_status=act,
                login_count=u.login_count or 0,
                last_login_at=u.last_login_at,
                last_seen_at=u.last_seen_at,
                created_at=u.created_at,
                lessons_completed=len(u_done),
                courses_passed=courses_passed,
                calculations_count=int(calc_counts.get(u.id, 0)),
                lab_sessions_count=int(lab_counts.get(u.id, 0)),
            )
        )

    return AdminUserListResponse(total=len(items), items=items)


def _csv_safe(value: object) -> object:
    """Neutralize spreadsheet formula injection in exported CSV text cells."""
    if isinstance(value, str) and value and value[0] in ("=", "+", "-", "@", "\t", "\r"):
        return f"'{value}"
    return value


@router.get("/users/export.csv")
async def export_users_csv(db: AsyncSession = Depends(get_db)) -> StreamingResponse:
    """Export all users and their activity metrics as UTF-8 CSV for the Founder."""
    listing = await list_admin_users(q="", status_filter="all", role_filter="all", db=db)
    buf = io.StringIO()
    buf.write("\ufeff")
    writer = csv.writer(buf)
    writer.writerow(
        [
            "Login",
            "F.I.O.",
            "Rol",
            "Holat",
            "Faollik",
            "Kirishlar soni",
            "Oxirgi faollik",
            "Tugatilgan darslar",
            "O'tilgan kurslar",
            "Kalkulyatorlar",
            "3D Lab sessiyalari",
            "Ro'yxatdan o'tgan sana",
        ]
    )
    for row in listing.items:
        writer.writerow(
            [
                _csv_safe(row.username),
                _csv_safe(row.full_name),
                _csv_safe(row.role),
                "Faol" if row.is_active else "Bloklangan",
                _csv_safe(row.activity_status),
                row.login_count,
                row.last_seen_at.isoformat() if row.last_seen_at else "",
                row.lessons_completed,
                row.courses_passed,
                row.calculations_count,
                row.lab_sessions_count,
                row.created_at.isoformat(),
            ]
        )
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="energy-academy-users.csv"'},
    )


@router.patch("/users/{user_id}/status", response_model=AdminActionResponse)
async def update_user_status(
    user_id: UUID,
    payload: AdminUserStatusUpdate,
    current_admin: User = Depends(require_roles("admin")),
    db: AsyncSession = Depends(get_db),
) -> AdminActionResponse:
    """Activate or deactivate a user account (Founder cannot disable self)."""
    if user_id == current_admin.id and not payload.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Founder o'z hisobini bloklay olmaydi",
        )
    user = (await db.execute(select(User).where(User.id == user_id))).scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Foydalanuvchi topilmadi")
    user.is_active = payload.is_active
    await db.commit()
    return AdminActionResponse(
        status="updated",
        user_id=user.id,
        detail="Foydalanuvchi faollashtirildi" if payload.is_active else "Foydalanuvchi bloklandi",
    )


@router.post("/users/{user_id}/reset-password", response_model=AdminActionResponse)
async def admin_reset_password(
    user_id: UUID,
    payload: AdminResetPasswordRequest,
    db: AsyncSession = Depends(get_db),
) -> AdminActionResponse:
    """Allow Founder to reset a forgotten password securely (stored as Argon2 hash)."""
    user = (await db.execute(select(User).where(User.id == user_id))).scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Foydalanuvchi topilmadi")
    user.password_hash = hash_password(payload.new_password)
    await db.commit()
    return AdminActionResponse(
        status="password_reset",
        user_id=user.id,
        detail=f"{user.username} uchun parol yangilandi",
    )


@router.get("/open-books")
async def get_open_books_status() -> dict:
    """Return the 12 verified legal open-access PDF textbooks and local download status."""
    books = []
    for b in OPEN_ACCESS_BOOKS_CATALOG:
        full_path = _STORAGE_ROOT / b["local_path"]
        books.append(
            {
                **b,
                "downloaded": full_path.exists(),
                "size_bytes": full_path.stat().st_size if full_path.exists() else 0,
            }
        )
    return {"total": len(books), "items": books}


class AdminCertificateStatusUpdate(BaseModel):
    status: Literal["valid", "revoked"]
    reason: str | None = Field(default=None, max_length=500)


class AdminUserFullNameUpdate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=150)


class AdminSupportTicketUpdate(BaseModel):
    status: Literal["open", "resolved"]
    admin_note: str | None = Field(default=None, max_length=500)


@router.get("/certificates")
async def admin_list_certificates(
    module_type: str | None = Query(default=None),
    cert_status: str | None = Query(default=None),
    q: str | None = Query(default=None),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """List all issued certificates with optional module, status, and search filters."""
    stmt = (
        select(Certificate, User.username)
        .join(User, User.id == Certificate.user_id)
        .order_by(Certificate.issued_at.desc())
    )
    if module_type:
        stmt = stmt.where(Certificate.module_type == module_type)
    if cert_status:
        stmt = stmt.where(Certificate.status == cert_status)
    if q:
        like = f"%{q.strip()}%"
        stmt = stmt.where(
            or_(
                Certificate.serial_number.ilike(like),
                Certificate.recipient_name.ilike(like),
                User.username.ilike(like),
            )
        )
    rows = (await db.execute(stmt)).all()
    items = [
        {
            "id": str(cert.id),
            "serial_number": cert.serial_number,
            "username": username,
            "recipient_name": cert.recipient_name,
            "module_type": cert.module_type,
            "course_title_uz": cert.course_title_uz,
            "score_pct": cert.score_pct,
            "is_distinction": cert.is_distinction,
            "is_master": cert.is_master,
            "status": cert.status,
            "revoked_reason": cert.revoked_reason,
            "issued_at": cert.issued_at.isoformat(),
        }
        for cert, username in rows
    ]
    return {"total": len(items), "items": items}


@router.get("/certificates/export.csv")
async def admin_export_certificates_csv(
    db: AsyncSession = Depends(get_db),
) -> StreamingResponse:
    """Export all issued certificates as UTF-8 CSV for Excel."""
    rows = (
        await db.execute(
            select(Certificate, User.username)
            .join(User, User.id == Certificate.user_id)
            .order_by(Certificate.issued_at.desc())
        )
    ).all()
    buf = io.StringIO()
    buf.write("\ufeff")
    writer = csv.writer(buf)
    writer.writerow(
        [
            "Seriya raqami",
            "Ism Familiya",
            "Login",
            "Kurs",
            "Modul",
            "Natija (%)",
            "Daraja",
            "Holat",
            "Berilgan sana",
        ]
    )
    for cert, username in rows:
        writer.writerow(
            [
                cert.serial_number,
                cert.recipient_name,
                username,
                cert.course_title_uz,
                cert.module_type,
                cert.score_pct,
                "Imtiyozli" if cert.is_distinction else "Standart",
                "Haqiqiy" if cert.status == "valid" else "Bekor qilingan",
                cert.issued_at.strftime("%d.%m.%Y"),
            ]
        )
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="energy-academy-certificates.csv"'},
    )


@router.patch("/certificates/{cert_id}/status")
async def admin_update_certificate_status(
    cert_id: UUID,
    payload: AdminCertificateStatusUpdate,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Revoke or restore an issued certificate."""
    cert = (await db.execute(select(Certificate).where(Certificate.id == cert_id))).scalar_one_or_none()
    if cert is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sertifikat topilmadi")
    cert.status = payload.status
    if payload.status == "revoked":
        cert.revoked_reason = payload.reason or "Ma’muriyat qarori bilan bekor qilingan"
        cert.revoked_at = datetime.now(timezone.utc)
    else:
        cert.revoked_reason = None
        cert.revoked_at = None
    await db.commit()
    return {"status": cert.status, "serial_number": cert.serial_number}


@router.patch("/users/{user_id}/full-name", response_model=AdminActionResponse)
async def admin_update_user_full_name(
    user_id: UUID,
    payload: AdminUserFullNameUpdate,
    db: AsyncSession = Depends(get_db),
) -> AdminActionResponse:
    """Allow Founder to correct a user's official full name (and sync to their valid certificates)."""
    user = (await db.execute(select(User).where(User.id == user_id))).scalar_one_or_none()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Foydalanuvchi topilmadi")
    clean_name = payload.full_name.strip()
    user.full_name = clean_name
    user_certs = (
        await db.execute(select(Certificate).where(Certificate.user_id == user.id))
    ).scalars().all()
    for c in user_certs:
        c.recipient_name = clean_name
    await db.commit()
    return AdminActionResponse(
        status="updated",
        user_id=user.id,
        detail=f"Rasmiy ism-familiya «{clean_name}» ga yangilandi",
    )


@router.get("/support-tickets")
async def admin_list_support_tickets(db: AsyncSession = Depends(get_db)) -> dict:
    """List user support requests (password resets, name fixes, bug reports)."""
    tickets = (
        await db.execute(select(SupportTicket).order_by(SupportTicket.created_at.desc()).limit(100))
    ).scalars().all()
    return {
        "total": len(tickets),
        "items": [
            {
                "id": str(t.id),
                "username": t.username,
                "contact_info": t.contact_info,
                "category": t.category,
                "message": t.message,
                "status": t.status,
                "admin_note": t.admin_note,
                "created_at": t.created_at.isoformat(),
                "resolved_at": t.resolved_at.isoformat() if t.resolved_at else None,
            }
            for t in tickets
        ],
    }


@router.patch("/support-tickets/{ticket_id}")
async def admin_update_support_ticket(
    ticket_id: UUID,
    payload: AdminSupportTicketUpdate,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Mark a support ticket as resolved or reopen it."""
    ticket = (
        await db.execute(select(SupportTicket).where(SupportTicket.id == ticket_id))
    ).scalar_one_or_none()
    if ticket is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Murojaat topilmadi")
    ticket.status = payload.status
    ticket.admin_note = payload.admin_note
    ticket.resolved_at = datetime.now(timezone.utc) if payload.status == "resolved" else None
    await db.commit()
    return {"id": str(ticket.id), "status": ticket.status}

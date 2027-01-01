"""Final exam gating (24h cooldown, anti-cheat randomization, AI topic analysis),
official A4 PDF certificates (Standart, Imtiyozli, 5th Master), public /verify,
5-tab leaderboard, and user support ticket endpoints.
"""

from __future__ import annotations

import random
from datetime import UTC, datetime, timedelta
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import HTMLResponse, Response
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.deps import get_current_user, get_db, get_optional_user
from app.models.core import (
    Certificate,
    Course,
    ExamAttempt,
    Lesson,
    SupportTicket,
    User,
    UserProgress,
)
from app.schemas.certificates import (
    CertificateResponse,
    ExamAttemptSummary,
    ExamQuestionOptionPublic,
    ExamQuestionPublic,
    FinalExamStatusResponse,
    FinalExamSubmitRequest,
    FinalExamSubmitResponse,
    LeaderboardEntry,
    LeaderboardResponse,
    MyCertificatesResponse,
    PublicVerifyResponse,
    SupportTicketCreateRequest,
    SupportTicketResponse,
    WeakTopicAdvice,
)
from app.services.certificate_pdf import generate_certificate_pdf_bytes, generate_certificate_png_bytes

router = APIRouter(tags=["certificates"])

PASSING_SCORE_PCT = 70.0
DISTINCTION_SCORE_PCT = 90.0
COOLDOWN_HOURS = 24
REQUIRED_MASTER_MODULES = ("thermal", "solar", "electrical", "audit")

_MODULE_PREFIX = {
    "thermal": "T",
    "solar": "S",
    "electrical": "E",
    "audit": "A",
    "master": "M",
}

_OFFICIAL_MODULE_TITLE_UZ = {
    "thermal": "Issiqlik energetikasi",
    "solar": "Quyosh energetikasi",
    "electrical": "Elektr energetikasi",
    "audit": "Energiya auditi",
    "master": "Energetika muhandisligi — To‘liq Akademik Dastur",
}



_DEMO_PREVIEW_CERTIFICATES: dict[str, dict[str, Any]] = {
    "EA-2027-T001": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Issiqlik energetikasi", "module_type": "thermal", "score_pct": 82.0, "is_distinction": False, "is_master": False},
    "EA-2027-T002": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Issiqlik energetikasi", "module_type": "thermal", "score_pct": 96.0, "is_distinction": True, "is_master": False},
    "EA-2027-S001": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Quyosh energetikasi", "module_type": "solar", "score_pct": 84.0, "is_distinction": False, "is_master": False},
    "EA-2027-S002": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Quyosh energetikasi", "module_type": "solar", "score_pct": 95.0, "is_distinction": True, "is_master": False},
    "EA-2027-E001": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Elektr energetikasi", "module_type": "electrical", "score_pct": 80.0, "is_distinction": False, "is_master": False},
    "EA-2027-E002": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Elektr energetikasi", "module_type": "electrical", "score_pct": 94.0, "is_distinction": True, "is_master": False},
    "EA-2027-A001": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Energiya auditi", "module_type": "audit", "score_pct": 82.0, "is_distinction": False, "is_master": False},
    "EA-2027-A002": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Energiya auditi", "module_type": "audit", "score_pct": 97.0, "is_distinction": True, "is_master": False},
    "EA-2027-M001": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Energetika muhandisligi — To‘liq Akademik Dastur", "module_type": "master", "score_pct": 84.0, "is_distinction": False, "is_master": True},
    "EA-2027-M002": {"recipient_name": "Alijonov Alijon", "course_title_uz": "Energetika muhandisligi — To‘liq Akademik Dastur", "module_type": "master", "score_pct": 96.0, "is_distinction": True, "is_master": True},
}
_DEMO_ISSUED_AT = datetime(2027, 2, 10, 12, 0, 0, tzinfo=UTC)


def _render_cert_error_html(title: str, message: str, serial: str) -> HTMLResponse:
    html = f"""<!doctype html>
<html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Energy Academy UZ</title>
<style>
body{{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:#08162c;color:#eef3f9;font-family:system-ui,-apple-system,sans-serif;padding:20px}}
.card{{max-width:440px;width:100%;background:#0f2342;border:1px solid rgba(212,175,55,.4);border-radius:20px;padding:28px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.45)}}
.brand{{font-size:13px;letter-spacing:1.5px;color:#f2d27a;font-weight:700;margin-bottom:14px}}
h1{{margin:0 0 10px;font-size:20px;color:#fff}}
p{{margin:0 0 18px;font-size:14px;line-height:1.55;color:#cbd5e1}}
.code{{display:inline-block;padding:6px 12px;border-radius:10px;background:rgba(255,255,255,.07);font-family:monospace;font-size:13px;color:#f2d27a;margin-bottom:18px}}
a{{display:inline-block;padding:10px 20px;border-radius:12px;background:#1c4e8e;color:#fff;text-decoration:none;font-size:14px;font-weight:600}}
</style></head><body><div class="card">
<div class="brand">ENERGY ACADEMY UZ</div>
<h1>{title}</h1>
<div class="code">{serial}</div>
<p>{message}</p>
<a href="https://energy-academy-lemon.vercel.app">Energy Academy UZ sahifasiga o‘tish</a>
</div></body></html>"""
    return HTMLResponse(content=html, status_code=404)


def _build_cert_urls(request: Request, serial: str) -> tuple[str, str]:
    base = str(request.base_url).rstrip("/")
    pdf_url = f"{base}/api/v1/certificates/{serial}/pdf"
    verify_url = f"https://energy-academy-lemon.vercel.app/verify/{serial}"
    return pdf_url, verify_url


def _to_cert_response(cert: Certificate, request: Request) -> CertificateResponse:
    pdf_url, verify_url = _build_cert_urls(request, cert.serial_number)
    return CertificateResponse(
        id=cert.id,
        serial_number=cert.serial_number,
        module_type=cert.module_type,
        recipient_name=cert.recipient_name,
        course_title_uz=cert.course_title_uz,
        score_pct=cert.score_pct,
        is_distinction=cert.is_distinction,
        is_master=cert.is_master,
        status=cert.status,
        revoked_reason=cert.revoked_reason,
        issued_at=cert.issued_at,
        pdf_url=pdf_url,
        verify_url=verify_url,
    )


async def _generate_next_serial(db: AsyncSession, module_type: str, year: int) -> str:
    prefix = _MODULE_PREFIX.get(module_type, "X")
    pattern = f"EA-{year}-{prefix}%"
    count = int(
        (
            await db.execute(
                select(func.count(Certificate.id)).where(Certificate.serial_number.like(pattern))
            )
        ).scalar_one()
        or 0
    )
    seq = count + 1
    while True:
        candidate = f"EA-{year}-{prefix}{seq:03d}"
        exists = (
            await db.execute(
                select(Certificate.id).where(Certificate.serial_number == candidate)
            )
        ).scalar_one_or_none()
        if exists is None:
            return candidate
        seq += 1


def _randomize_exam_questions(exam_items: list[dict[str, Any]]) -> list[ExamQuestionPublic]:
    """Randomize both question order and option order while keeping original option_key."""
    shuffled_items = list(exam_items)
    random.shuffle(shuffled_items)
    public_questions: list[ExamQuestionPublic] = []

    for q in shuffled_items:
        options_i18n: dict[str, list[str]] = q.get("options_i18n", {})
        uz_opts = options_i18n.get("uz") or options_i18n.get("en") or []
        ru_opts = options_i18n.get("ru") or uz_opts
        en_opts = options_i18n.get("en") or uz_opts
        opt_indices = list(range(len(uz_opts)))
        random.shuffle(opt_indices)

        opts: list[ExamQuestionOptionPublic] = []
        for idx in opt_indices:
            opts.append(
                ExamQuestionOptionPublic(
                    option_key=idx,
                    text_i18n={
                        "uz": uz_opts[idx] if idx < len(uz_opts) else "",
                        "ru": ru_opts[idx] if idx < len(ru_opts) else (uz_opts[idx] if idx < len(uz_opts) else ""),
                        "en": en_opts[idx] if idx < len(en_opts) else (uz_opts[idx] if idx < len(uz_opts) else ""),
                    },
                )
            )

        public_questions.append(
            ExamQuestionPublic(
                id=str(q["id"]),
                lesson_order=int(q.get("lesson_order", 1)),
                question_i18n=dict(q.get("question_i18n", {})),
                options=opts,
            )
        )
    return public_questions


async def _get_course_gating_state(
    db: AsyncSession,
    course: Course,
    user: User,
) -> tuple[int, int, bool]:
    total_lessons = len(course.lessons)
    if total_lessons == 0:
        return 0, 0, False
    lesson_ids = [les.id for les in course.lessons]
    completed_count = int(
        (
            await db.execute(
                select(func.count(UserProgress.id)).where(
                    UserProgress.user_id == user.id,
                    UserProgress.lesson_id.in_(lesson_ids),
                    UserProgress.completed.is_(True),
                )
            )
        ).scalar_one()
        or 0
    )
    return total_lessons, completed_count, completed_count >= total_lessons


@router.get("/courses/{slug}/final-exam", response_model=FinalExamStatusResponse)
async def get_final_exam(
    slug: str,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> FinalExamStatusResponse:
    """Return final exam gating status, 24h cooldown info, and randomized 15-question exam."""
    course = (
        await db.execute(
            select(Course).options(selectinload(Course.lessons)).where(Course.slug == slug)
        )
    ).scalar_one_or_none()
    if course is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

    exam_items = list(course.final_exam_data or [])
    has_exam = len(exam_items) > 0
    total_lessons, completed_lessons, unlocked = await _get_course_gating_state(
        db, course, current_user
    )

    existing_cert = (
        await db.execute(
            select(Certificate).where(
                Certificate.user_id == current_user.id,
                Certificate.module_type == course.module_type,
            )
        )
    ).scalar_one_or_none()

    last_attempt = (
        await db.execute(
            select(ExamAttempt)
            .where(
                ExamAttempt.user_id == current_user.id,
                ExamAttempt.course_id == course.id,
            )
            .order_by(ExamAttempt.attempted_at.desc())
            .limit(1)
        )
    ).scalar_one_or_none()

    now = datetime.now(UTC)
    cooldown_active = False
    remaining_seconds = 0
    next_retake_at: datetime | None = None
    if last_attempt is not None and not last_attempt.passed and last_attempt.next_retake_at:
        retake_utc = (
            last_attempt.next_retake_at
            if last_attempt.next_retake_at.tzinfo
            else last_attempt.next_retake_at.replace(tzinfo=UTC)
        )
        if retake_utc > now:
            cooldown_active = True
            next_retake_at = retake_utc
            remaining_seconds = int((retake_utc - now).total_seconds())

    questions: list[ExamQuestionPublic] = []
    if unlocked and has_exam and not cooldown_active:
        questions = _randomize_exam_questions(exam_items)

    return FinalExamStatusResponse(
        course_slug=course.slug,
        course_title_uz=_OFFICIAL_MODULE_TITLE_UZ.get(course.module_type, course.title_i18n.get("uz", course.slug)),
        module_type=course.module_type,
        total_lessons=total_lessons,
        completed_lessons=completed_lessons,
        unlocked=unlocked and has_exam,
        has_exam=has_exam,
        cooldown_active=cooldown_active,
        next_retake_at=next_retake_at,
        remaining_seconds=remaining_seconds,
        existing_certificate=_to_cert_response(existing_cert, request) if existing_cert else None,
        last_attempt=(
            ExamAttemptSummary(
                id=last_attempt.id,
                score_pct=last_attempt.score_pct,
                correct_count=last_attempt.correct_count,
                total_questions=last_attempt.total_questions,
                passed=last_attempt.passed,
                is_distinction=last_attempt.is_distinction,
                weak_topics=[WeakTopicAdvice(**wt) for wt in (last_attempt.weak_topics or [])],
                attempted_at=last_attempt.attempted_at,
                next_retake_at=last_attempt.next_retake_at,
            )
            if last_attempt
            else None
        ),
        questions=questions,
    )


@router.post("/courses/{slug}/final-exam/submit", response_model=FinalExamSubmitResponse)
async def submit_final_exam(
    slug: str,
    payload: FinalExamSubmitRequest,
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> FinalExamSubmitResponse:
    """Grade the 15-question final exam, enforce 24h cooldown, run AI weak-topic analysis,
    and auto-issue module certificate (>=70%) + 5th Master certificate when all 4 modules pass.
    """
    course = (
        await db.execute(
            select(Course).options(selectinload(Course.lessons)).where(Course.slug == slug)
        )
    ).scalar_one_or_none()
    if course is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

    exam_items = list(course.final_exam_data or [])
    if not exam_items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ushbu kurs uchun yakuniy imtihon hali yuklanmagan",
        )

    total_lessons, completed_lessons, unlocked = await _get_course_gating_state(
        db, course, current_user
    )
    if not unlocked:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Yakuniy imtihon qulflangan: avval barcha {total_lessons} ta mavzuni yakunlang ({completed_lessons}/{total_lessons})",
        )

    now = datetime.now(UTC)
    last_attempt = (
        await db.execute(
            select(ExamAttempt)
            .where(
                ExamAttempt.user_id == current_user.id,
                ExamAttempt.course_id == course.id,
            )
            .order_by(ExamAttempt.attempted_at.desc())
            .limit(1)
        )
    ).scalar_one_or_none()
    if last_attempt is not None and not last_attempt.passed and last_attempt.next_retake_at:
        retake_utc = (
            last_attempt.next_retake_at
            if last_attempt.next_retake_at.tzinfo
            else last_attempt.next_retake_at.replace(tzinfo=UTC)
        )
        if retake_utc > now:
            hours_left = max(1, int((retake_utc - now).total_seconds() // 3600) + 1)
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=f"Qayta topshirish 24 soatlik cheklovda. Taxminan {hours_left} soatdan keyin urinib ko‘ring.",
            )

    # Map lesson_order -> title_uz for AI weak-topic guidance
    lesson_title_map: dict[int, str] = {
        les.order_index: str(les.title_i18n.get("uz", f"{les.order_index}-dars"))
        for les in course.lessons
    }

    correct_count = 0
    wrong_by_lesson: dict[int, int] = {}
    for q in exam_items:
        qid = str(q["id"])
        correct_idx = int(q["correct_index"])
        selected = payload.answers.get(qid)
        if selected is not None and int(selected) == correct_idx:
            correct_count += 1
        else:
            l_order = int(q.get("lesson_order", 1))
            wrong_by_lesson[l_order] = wrong_by_lesson.get(l_order, 0) + 1

    total_q = len(exam_items)
    score_pct = round((correct_count / total_q) * 100.0, 2)
    passed = score_pct >= PASSING_SCORE_PCT
    is_distinction = score_pct >= DISTINCTION_SCORE_PCT

    weak_topics: list[WeakTopicAdvice] = []
    for l_order, wrong_cnt in sorted(wrong_by_lesson.items(), key=lambda x: (-x[1], x[0])):
        l_title = lesson_title_map.get(l_order, f"{l_order}-mavzu")
        weak_topics.append(
            WeakTopicAdvice(
                lesson_order=l_order,
                lesson_title=l_title,
                wrong_count=wrong_cnt,
                advice_uz=(
                    f"{l_order}-mavzu («{l_title}») bo‘yicha {wrong_cnt} ta xato aniqlandi. "
                    "Ushbu darsdagi formulalar va amaliy masalalarni qayta ko‘rib chiqing."
                ),
            )
        )

    next_retake_at = None if passed else (now + timedelta(hours=COOLDOWN_HOURS))
    attempt = ExamAttempt(
        user_id=current_user.id,
        course_id=course.id,
        score_pct=score_pct,
        correct_count=correct_count,
        total_questions=total_q,
        passed=passed,
        is_distinction=is_distinction,
        weak_topics=[wt.model_dump() for wt in weak_topics],
        attempted_at=now,
        next_retake_at=next_retake_at,
    )
    db.add(attempt)

    issued_cert: Certificate | None = None
    master_cert: Certificate | None = None

    if passed:
        existing_cert = (
            await db.execute(
                select(Certificate).where(
                    Certificate.user_id == current_user.id,
                    Certificate.module_type == course.module_type,
                )
            )
        ).scalar_one_or_none()
        official_title = _OFFICIAL_MODULE_TITLE_UZ.get(
            course.module_type, course.title_i18n.get("uz", course.slug)
        )
        if existing_cert is None:
            serial = await _generate_next_serial(db, course.module_type, now.year)
            issued_cert = Certificate(
                serial_number=serial,
                user_id=current_user.id,
                course_id=course.id,
                module_type=course.module_type,
                recipient_name=current_user.full_name,
                course_title_uz=official_title,
                score_pct=score_pct,
                is_distinction=is_distinction,
                is_master=False,
                status="valid",
                issued_at=now,
            )
            db.add(issued_cert)
            await db.flush()
        else:
            # Keep best score if user retakes and improves, never overwrite revoked
            if existing_cert.status == "valid" and score_pct > existing_cert.score_pct:
                existing_cert.score_pct = score_pct
                existing_cert.is_distinction = existing_cert.is_distinction or is_distinction
            issued_cert = existing_cert

        # Check if all 4 required modules now have valid certificates -> auto-issue 5th Master!
        user_valid_certs = (
            await db.execute(
                select(Certificate).where(
                    Certificate.user_id == current_user.id,
                    Certificate.status == "valid",
                    Certificate.module_type.in_(REQUIRED_MASTER_MODULES),
                )
            )
        ).scalars().all()
        earned_types = {c.module_type for c in user_valid_certs}
        if all(m in earned_types for m in REQUIRED_MASTER_MODULES):
            avg_master_score = round(
                sum(c.score_pct for c in user_valid_certs) / len(REQUIRED_MASTER_MODULES), 2
            )
            master_distinction = avg_master_score >= DISTINCTION_SCORE_PCT
            existing_master = (
                await db.execute(
                    select(Certificate).where(
                        Certificate.user_id == current_user.id,
                        Certificate.module_type == "master",
                    )
                )
            ).scalar_one_or_none()
            if existing_master is None:
                m_serial = await _generate_next_serial(db, "master", now.year)
                master_cert = Certificate(
                    serial_number=m_serial,
                    user_id=current_user.id,
                    course_id=None,
                    module_type="master",
                    recipient_name=current_user.full_name,
                    course_title_uz=_OFFICIAL_MODULE_TITLE_UZ["master"],
                    score_pct=avg_master_score,
                    is_distinction=master_distinction,
                    is_master=True,
                    status="valid",
                    issued_at=now,
                )
                db.add(master_cert)
                await db.flush()
            else:
                master_cert = existing_master

    await db.commit()

    if passed:
        if is_distinction:
            ai_summary = (
                f"Tabriklaymiz! {score_pct:.0f}% natija bilan imtiyozli darajada o‘tdingiz. "
                "Rasmiy A4 PDF sertifikatingiz tayyor."
            )
        else:
            ai_summary = (
                f"Tabriklaymiz! {score_pct:.0f}% natija bilan sinovdan muvaffaqiyatli o‘tdingiz. "
                "Rasmiy A4 PDF sertifikatingiz tayyor."
            )
    else:
        top_nums = ", ".join(f"{wt.lesson_order}-mavzu" for wt in weak_topics[:3])
        ai_summary = (
            f"Natijangiz {score_pct:.0f}% (o‘tish bali — 70%). Sertifikat berilmadi. "
            f"AI-ustoz tahlili: avvalo {top_nums or 'asosiy mavzular'}ni qayta takrorlang. "
            "Qayta topshirish 24 soatdan keyin ochiladi."
        )

    return FinalExamSubmitResponse(
        score_pct=score_pct,
        correct_count=correct_count,
        total_questions=total_q,
        passed=passed,
        is_distinction=is_distinction,
        weak_topics=weak_topics,
        ai_summary_uz=ai_summary,
        next_retake_at=next_retake_at,
        certificate=_to_cert_response(issued_cert, request) if issued_cert else None,
        master_certificate=_to_cert_response(master_cert, request) if master_cert else None,
    )


@router.get("/certificates/my", response_model=MyCertificatesResponse)
async def list_my_certificates(
    request: Request,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> MyCertificatesResponse:
    """Return authenticated user's earned certificates and 4-module Master progress."""
    certs = (
        await db.execute(
            select(Certificate)
            .where(Certificate.user_id == current_user.id)
            .order_by(Certificate.is_master.desc(), Certificate.issued_at.desc())
        )
    ).scalars().all()

    completed_modules = [
        c.module_type
        for c in certs
        if c.status == "valid" and c.module_type in REQUIRED_MASTER_MODULES
    ]
    has_master = any(c.is_master and c.status == "valid" for c in certs)
    return MyCertificatesResponse(
        certificates=[_to_cert_response(c, request) for c in certs],
        completed_modules=completed_modules,
        total_modules=len(REQUIRED_MASTER_MODULES),
        has_master=has_master,
    )


@router.get("/certificates/{serial}/verify", response_model=PublicVerifyResponse)
@router.get("/certificates/verify/{serial}", response_model=PublicVerifyResponse)
async def verify_certificate_public(
    serial: str,
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> PublicVerifyResponse:
    """Public employer/QR verification endpoint by certificate serial number."""
    clean_serial = serial.strip().upper()
    cert = (
        await db.execute(select(Certificate).where(Certificate.serial_number == clean_serial))
    ).scalar_one_or_none()
    if cert is None:
        demo = _DEMO_PREVIEW_CERTIFICATES.get(clean_serial)
        if demo is not None:
            pdf_url, _ = _build_cert_urls(request, clean_serial)
            return PublicVerifyResponse(
                found=True,
                serial_number=clean_serial,
                status="valid",
                recipient_name=demo["recipient_name"],
                course_title_uz=demo["course_title_uz"],
                module_type=demo["module_type"],
                score_pct=demo["score_pct"],
                is_distinction=demo["is_distinction"],
                is_master=demo["is_master"],
                issued_at=_DEMO_ISSUED_AT,
                revoked_reason=None,
                pdf_url=pdf_url,
            )
        return PublicVerifyResponse(
            found=False,
            serial_number=clean_serial,
            status="not_found",
        )
    pdf_url, _ = _build_cert_urls(request, cert.serial_number)
    return PublicVerifyResponse(
        found=True,
        serial_number=cert.serial_number,
        status="valid" if cert.status == "valid" else "revoked",
        recipient_name=cert.recipient_name,
        course_title_uz=cert.course_title_uz,
        module_type=cert.module_type,
        score_pct=cert.score_pct,
        is_distinction=cert.is_distinction,
        is_master=cert.is_master,
        issued_at=cert.issued_at,
        revoked_reason=cert.revoked_reason,
        pdf_url=pdf_url if cert.status == "valid" else None,
    )


@router.get("/certificates/{serial}/pdf")
async def download_certificate_pdf(
    serial: str,
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> Response:
    """Stream the official A4 Landscape PDF certificate directly."""
    clean_serial = serial.strip().upper()
    cert = (
        await db.execute(select(Certificate).where(Certificate.serial_number == clean_serial))
    ).scalar_one_or_none()
    base = str(request.base_url).rstrip("/")
    pdf_url = f"{base}/api/v1/certificates/{clean_serial}/pdf"

    if cert is None:
        demo = _DEMO_PREVIEW_CERTIFICATES.get(clean_serial)
        if demo is None:
            return _render_cert_error_html(
                "Sertifikat topilmadi",
                "Ushbu seriya raqamiga ega rasmiy sertifikat Energy Academy UZ bazasida mavjud emas.",
                clean_serial,
            )
        pdf_bytes = generate_certificate_pdf_bytes(
            serial_number=clean_serial,
            recipient_name=demo["recipient_name"],
            course_title_uz=demo["course_title_uz"],
            score_pct=demo["score_pct"],
            is_distinction=demo["is_distinction"],
            is_master=demo["is_master"],
            issued_at=_DEMO_ISSUED_AT,
            qr_target_url=pdf_url,
        )
    else:
        if cert.status != "valid":
            return _render_cert_error_html(
                "Sertifikat bekor qilingan",
                cert.revoked_reason or "Ushbu sertifikat ma’muriyat qarori bilan bekor qilingan.",
                cert.serial_number,
            )
        pdf_bytes = generate_certificate_pdf_bytes(
            serial_number=cert.serial_number,
            recipient_name=cert.recipient_name,
            course_title_uz=cert.course_title_uz,
            score_pct=cert.score_pct,
            is_distinction=cert.is_distinction,
            is_master=cert.is_master,
            issued_at=cert.issued_at,
            qr_target_url=pdf_url,
        )

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'inline; filename="{clean_serial}.pdf"',
            "Cache-Control": "public, max-age=300",
        },
    )


@router.get("/certificates/{serial}/image")
async def view_certificate_image(
    serial: str,
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> Response:
    """Return the official certificate directly as a crisp PNG image."""
    clean_serial = serial.strip().upper()
    cert = (
        await db.execute(select(Certificate).where(Certificate.serial_number == clean_serial))
    ).scalar_one_or_none()
    base = str(request.base_url).rstrip("/")
    pdf_url = f"{base}/api/v1/certificates/{clean_serial}/pdf"

    if cert is None:
        demo = _DEMO_PREVIEW_CERTIFICATES.get(clean_serial)
        if demo is None:
            return _render_cert_error_html(
                "Sertifikat topilmadi",
                "Ushbu seriya raqamiga ega rasmiy sertifikat Energy Academy UZ bazasida mavjud emas.",
                clean_serial,
            )
        png_bytes = generate_certificate_png_bytes(
            serial_number=clean_serial,
            recipient_name=demo["recipient_name"],
            course_title_uz=demo["course_title_uz"],
            score_pct=demo["score_pct"],
            is_distinction=demo["is_distinction"],
            is_master=demo["is_master"],
            issued_at=_DEMO_ISSUED_AT,
            qr_target_url=pdf_url,
            dpi=200,
        )
    else:
        if cert.status != "valid":
            return _render_cert_error_html(
                "Sertifikat bekor qilingan",
                cert.revoked_reason or "Ushbu sertifikat ma’muriyat qarori bilan bekor qilingan.",
                cert.serial_number,
            )
        png_bytes = generate_certificate_png_bytes(
            serial_number=cert.serial_number,
            recipient_name=cert.recipient_name,
            course_title_uz=cert.course_title_uz,
            score_pct=cert.score_pct,
            is_distinction=cert.is_distinction,
            is_master=cert.is_master,
            issued_at=cert.issued_at,
            qr_target_url=pdf_url,
            dpi=200,
        )

    return Response(
        content=png_bytes,
        media_type="image/png",
        headers={
            "Content-Disposition": f'inline; filename="{clean_serial}.png"',
            "Cache-Control": "public, max-age=300",
        },
    )


@router.get("/leaderboard", response_model=LeaderboardResponse)
async def get_leaderboard(db: AsyncSession = Depends(get_db)) -> LeaderboardResponse:
    """Return 5-tab public leaderboard: overall academy + 4 engineering domains."""
    certs = (
        await db.execute(
            select(Certificate, User.username)
            .join(User, User.id == Certificate.user_id)
            .where(Certificate.status == "valid", User.is_active.is_(True))
        )
    ).all()

    by_user: dict[str, dict[str, Any]] = {}
    by_domain: dict[str, list[tuple[str, str, float, bool]]] = {
        "thermal": [],
        "solar": [],
        "electrical": [],
        "audit": [],
    }

    for cert, username in certs:
        uid = str(cert.user_id)
        entry = by_user.setdefault(
            uid,
            {
                "full_name": cert.recipient_name,
                "username": username,
                "scores": [],
                "certs_count": 0,
                "has_master": False,
            },
        )
        if cert.is_master:
            entry["has_master"] = True
        elif cert.module_type in by_domain:
            entry["scores"].append(cert.score_pct)
            entry["certs_count"] += 1
            by_domain[cert.module_type].append(
                (cert.recipient_name, username, cert.score_pct, cert.is_distinction)
            )

    overall_sorted = sorted(
        [v for v in by_user.values() if v["certs_count"] > 0],
        key=lambda v: (
            1 if v["has_master"] else 0,
            v["certs_count"],
            sum(v["scores"]) / max(1, len(v["scores"])),
        ),
        reverse=True,
    )[:50]

    overall_entries = [
        LeaderboardEntry(
            rank=idx + 1,
            full_name=v["full_name"],
            username=v["username"],
            score_pct=round(sum(v["scores"]) / max(1, len(v["scores"])), 1),
            certificates_count=v["certs_count"],
            is_distinction=(sum(v["scores"]) / max(1, len(v["scores"]))) >= DISTINCTION_SCORE_PCT,
            has_master=v["has_master"],
        )
        for idx, v in enumerate(overall_sorted)
    ]

    def _build_domain(mod: str) -> list[LeaderboardEntry]:
        rows = sorted(by_domain[mod], key=lambda r: r[2], reverse=True)[:50]
        return [
            LeaderboardEntry(
                rank=idx + 1,
                full_name=r[0],
                username=r[1],
                score_pct=round(r[2], 1),
                certificates_count=1,
                is_distinction=r[3],
                has_master=False,
            )
            for idx, r in enumerate(rows)
        ]

    return LeaderboardResponse(
        overall=overall_entries,
        thermal=_build_domain("thermal"),
        solar=_build_domain("solar"),
        electrical=_build_domain("electrical"),
        audit=_build_domain("audit"),
    )


@router.post(
    "/support/tickets",
    response_model=SupportTicketResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_support_ticket(
    payload: SupportTicketCreateRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> SupportTicketResponse:
    """Allow users (even when logged out for password reset) to notify the admin."""
    ticket = SupportTicket(
        user_id=current_user.id if current_user else None,
        username=(
            current_user.username
            if current_user
            else (payload.username.strip().lower() if payload.username else None)
        ),
        contact_info=payload.contact_info.strip() if payload.contact_info else None,
        category=payload.category,
        message=payload.message.strip(),
        status="open",
    )
    db.add(ticket)
    await db.commit()
    await db.refresh(ticket)
    return SupportTicketResponse.model_validate(ticket)

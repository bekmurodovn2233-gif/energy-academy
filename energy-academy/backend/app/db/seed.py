"""Idempotent database seeder for Energy Academy UZ.

- Removes all legacy generic lessons and obsolete courses.
- Ensures the exact 4 official courses exist with exact approved Uzbek names:
  1. Issiqlik energetikasi  (10 lessons × 5 quizzes + 15-question final exam)
  2. Quyosh energetikasi    (10 lessons × 5 quizzes + 15-question final exam)
  3. Elektr energetikasi    (10 lessons × 5 quizzes + 15-question final exam)
  4. Energiya auditi        (10 lessons × 5 quizzes + 15-question final exam)
"""

from __future__ import annotations

import asyncio
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.db.audit_curriculum import AUDIT_FINAL_EXAM, AUDIT_LESSONS
from app.db.electrical_curriculum import ELECTRICAL_FINAL_EXAM, ELECTRICAL_LESSONS
from app.db.solar_curriculum import SOLAR_FINAL_EXAM, SOLAR_LESSONS
from app.db.thermal_curriculum import THERMAL_FINAL_EXAM, THERMAL_LESSONS
from app.models.core import Course, Lesson

OFFICIAL_COURSES: list[dict[str, Any]] = [
    {
        "slug": "thermal-power-engineering",
        "module_type": "thermal",
        "title_i18n": {
            "uz": "Issiqlik energetikasi",
            "ru": "Теплоэнергетика",
            "en": "Thermal Power Engineering",
        },
        "description_i18n": {
            "uz": "Fundamentdan amaliy hisob-kitobgacha: termodinamika, issiqlik uzatish, bug‘ va qozon qurilmalari, issiqlik tarmoqlari hamda energiya hisobini qamrab olgan 10 ta darslik tizimli kurs.",
            "ru": "Системный курс из 10 уроков: термодинамика, теплопередача, котельные установки, тепловые сети (ШНК) и учёт тепловой энергии (EN 1434).",
            "en": "Structured 10-lesson engineering course covering thermodynamics, heat transfer, steam boilers, district heating (ShNQ), and EN 1434 heat metering.",
        },
        "difficulty": "intermediate",
        "duration_hours": 15,
        "linked_lab": "thermal_turbine",
        "order_index": 1,
        "lessons": THERMAL_LESSONS,
        "final_exam_data": THERMAL_FINAL_EXAM,
    },
    {
        "slug": "solar-energy-engineering",
        "module_type": "solar",
        "title_i18n": {
            "uz": "Quyosh energetikasi",
            "ru": "Солнечная энергетика",
            "en": "Solar Energy Engineering",
        },
        "description_i18n": {
            "uz": "Fundamentdan amaliy loyihalashgacha: quyosh radiatsiyasi, fotoelementlar, TOPCon panellar, invertorlar, LiFePO4 BESS, elektr himoyasi, O‘zbekiston qonunchiligi (PQ-57, O‘RQ-1014, VMQ-243) va IEC 62446-1 sinovini qamrab olgan 10 ta darslik tizimli kurs.",
            "ru": "Системный курс из 10 уроков по ФЭС: солнечная радиация, панели TOPCon, инверторы, BESS LiFePO4, электрозащита, законодательство Узбекистана и пусконаладка IEC 62446-1.",
            "en": "Structured 10-lesson PV engineering course covering solar radiation, TOPCon modules, inverters, LiFePO4 BESS, protection, Uzbekistan solar laws, PVsyst/LCOE, and IEC 62446-1 commissioning.",
        },
        "difficulty": "intermediate",
        "duration_hours": 15,
        "linked_lab": "solar_tracker",
        "order_index": 2,
        "lessons": SOLAR_LESSONS,
        "final_exam_data": SOLAR_FINAL_EXAM,
    },
    {
        "slug": "electrical-power-engineering",
        "module_type": "electrical",
        "title_i18n": {
            "uz": "Elektr energetikasi",
            "ru": "Электроэнергетика",
            "en": "Electrical Power Engineering",
        },
        "description_i18n": {
            "uz": "Fundamentdan amaliy tarmoq hisob-kitobigacha: 3 fazali zanjirlar, reaktiv quvvat (UKRM), transformatorlar, EUL/XLPE liniyalar, GOST 32144-2013 elektr sifati, tarmoq isroflari, qisqa tutashuv, RZA va Smart Grid (IEC 61850) ni qamrab olgan 10 ta darslik tizimli kurs.",
            "ru": "Системный курс из 10 уроков по электроэнергетике: трёхфазные цепи, компенсация реактивной мощности (УКРМ), трансформаторы, ВЛ/КЛ, качество энергии ГОСТ 32144-2013, потери, токи КЗ, РЗА и Smart Grid (IEC 61850).",
            "en": "Structured 10-lesson power engineering course covering 3-phase circuits, reactive power compensation, transformers, overhead/XLPE lines, power quality (GOST 32144-2013), grid losses, short-circuit/protection (RZA), and Smart Grid (IEC 61850).",
        },
        "difficulty": "intermediate",
        "duration_hours": 15,
        "linked_lab": "substation_110kv",
        "order_index": 3,
        "lessons": ELECTRICAL_LESSONS,
        "final_exam_data": ELECTRICAL_FINAL_EXAM,
    },
    {
        "slug": "energy-audit",
        "module_type": "audit",
        "title_i18n": {
            "uz": "Energiya auditi",
            "ru": "Энергетический аудит",
            "en": "Energy Audit",
        },
        "description_i18n": {
            "uz": "Fundamentdan amaliy xulosagacha: O‘RQ-940, VMQ-690 va VMQ-673 qonunchiligi, energiya birliklari va CO₂, 7 ta o‘lchov asbobi, SHNQ 2.01.04/18 bino issiqlik balansi, elektr va HVAC auditi, ECM iqtisodiy tahlili hamda A–G energetika pasportini qamrab olgan 10 ta darslik tizimli kurs.",
            "ru": "Системный курс из 10 уроков по энергоаудиту: законодательство ЗРУ-940, ПКМ-690/673, приборы и тепловизор, тепловой баланс ШНК 2.01.04/18, аудит электрики и ОВК, расчёт ECM (SPP/NPV) и энергопаспорт A–G.",
            "en": "Structured 10-lesson energy audit course covering Uzbekistan laws (O‘RQ-940, VMQ-690/673), units & CO₂, field instruments, ShNQ 2.01.04/18 building heat balance, electrical/HVAC audits, ECM economics (SPP/NPV), and A–G Energy Passports.",
        },
        "difficulty": "intermediate",
        "duration_hours": 15,
        "linked_lab": None,
        "order_index": 4,
        "lessons": AUDIT_LESSONS,
        "final_exam_data": AUDIT_FINAL_EXAM,
    },
]


async def seed_database(session: AsyncSession) -> dict[str, int]:
    """Synchronize the exact 4 official courses, purge old generic lessons, and seed all 4 modules."""
    # Migrate legacy slug `energy-audit-iso50002` -> `energy-audit` if present
    legacy_audit = (
        await session.execute(select(Course).where(Course.slug == "energy-audit-iso50002"))
    ).scalar_one_or_none()
    if legacy_audit is not None:
        new_audit = (
            await session.execute(select(Course).where(Course.slug == "energy-audit"))
        ).scalar_one_or_none()
        if new_audit is None:
            legacy_audit.slug = "energy-audit"
            await session.flush()
        else:
            await session.delete(legacy_audit)
            await session.flush()

    courses_synced = 0
    lessons_synced = 0

    for c_data in OFFICIAL_COURSES:
        course = (
            await session.execute(select(Course).where(Course.slug == c_data["slug"]))
        ).scalar_one_or_none()

        if course is None:
            course = Course(
                slug=c_data["slug"],
                module_type=c_data["module_type"],
                title_i18n=c_data["title_i18n"],
                description_i18n=c_data["description_i18n"],
                difficulty=c_data["difficulty"],
                duration_hours=c_data["duration_hours"],
                linked_lab=c_data["linked_lab"],
                order_index=c_data["order_index"],
                final_exam_data=c_data["final_exam_data"],
            )
            session.add(course)
            await session.flush()
        else:
            course.module_type = c_data["module_type"]
            course.title_i18n = c_data["title_i18n"]
            course.description_i18n = c_data["description_i18n"]
            course.difficulty = c_data["difficulty"]
            course.duration_hours = c_data["duration_hours"]
            course.linked_lab = c_data["linked_lab"]
            course.order_index = c_data["order_index"]
            course.final_exam_data = c_data["final_exam_data"]
        courses_synced += 1

        desired_lessons: list[dict[str, Any]] = c_data["lessons"]
        desired_orders = {
            int(les.get("order_index", les.get("order"))) for les in desired_lessons
        }

        # Delete any obsolete lessons (e.g. old 16 generic lessons) not in desired_orders
        existing_lessons = (
            await session.execute(select(Lesson).where(Lesson.course_id == course.id))
        ).scalars().all()
        existing_by_order: dict[int, Lesson] = {}
        for ex in existing_lessons:
            if ex.order_index not in desired_orders:
                await session.delete(ex)
            else:
                existing_by_order[ex.order_index] = ex
        await session.flush()

        for les_data in desired_lessons:
            ord_idx = int(les_data.get("order_index", les_data.get("order")))
            formulas = les_data.get("formulas", [])
            ex_les = existing_by_order.get(ord_idx)
            if ex_les is None:
                session.add(
                    Lesson(
                        course_id=course.id,
                        order_index=ord_idx,
                        title_i18n=les_data["title_i18n"],
                        content_i18n=les_data["content_i18n"],
                        formulas=formulas,
                        quiz_data=les_data["quiz_data"],
                    )
                )
            else:
                ex_les.title_i18n = les_data["title_i18n"]
                ex_les.content_i18n = les_data["content_i18n"]
                ex_les.formulas = formulas
                ex_les.quiz_data = les_data["quiz_data"]
            lessons_synced += 1

    await session.commit()
    return {"courses_synced": courses_synced, "lessons_synced": lessons_synced}


async def _main() -> None:
    async with AsyncSessionLocal() as session:
        stats = await seed_database(session)
    print(
        f"Database seed complete: courses_synced={stats['courses_synced']}, "
        f"lessons_synced={stats['lessons_synced']}"
    )


if __name__ == "__main__":
    asyncio.run(_main())

"""Engineering calculators and user-scoped calculation history REST API router."""

from typing import Any, Literal
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.deps import get_current_user, get_db, get_optional_user
from app.models.core import CalculationHistory, User
from app.schemas.calculators import (
    AuditCalcRequest,
    AuditCalcResponse,
    CalculationHistoryItem,
    CalculationHistoryListResponse,
    ElectricalCalcRequest,
    ElectricalCalcResponse,
    SolarCalcRequest,
    SolarCalcResponse,
    SolarRegionsResponse,
    ThermalCalcRequest,
    ThermalCalcResponse,
)
from app.services.calculators import (
    calculate_audit,
    calculate_electrical,
    calculate_solar,
    calculate_thermal,
    list_solar_regions,
)

router = APIRouter(prefix="/calculators", tags=["calculators"])


async def _persist_calculation(
    db: AsyncSession,
    user: User | None,
    *,
    save_to_history: bool,
    module_type: str,
    calculator_name: str,
    inputs: dict[str, Any],
    outputs: dict[str, Any],
) -> UUID | None:
    """Save calculation snapshot to calculation_history when authenticated and enabled."""
    if user is None or not save_to_history:
        return None
    record = CalculationHistory(
        user_id=user.id,
        module_type=module_type,
        calculator_name=calculator_name,
        inputs=inputs,
        outputs=outputs,
    )
    db.add(record)
    await db.commit()
    await db.refresh(record)
    return record.id


@router.post("/thermal", response_model=ThermalCalcResponse)
async def run_thermal_calculator(
    payload: ThermalCalcRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> ThermalCalcResponse:
    """Run Rankine cycle / thermal power plant engineering calculation."""
    outputs, charts = calculate_thermal(payload)
    inputs_dict = payload.model_dump(exclude={"save_to_history"})
    calc_id = await _persist_calculation(
        db,
        current_user,
        save_to_history=payload.save_to_history,
        module_type="thermal",
        calculator_name="rankine_cycle",
        inputs=inputs_dict,
        outputs=outputs.model_dump(),
    )
    return ThermalCalcResponse(
        calculation_id=calc_id,
        module_type="thermal",
        inputs=inputs_dict,
        outputs=outputs,
        charts=charts,
    )


@router.get("/solar/regions", response_model=SolarRegionsResponse)
async def get_solar_regions() -> SolarRegionsResponse:
    """Return Uzbekistan regional solar irradiance (PSH) reference dataset."""
    return SolarRegionsResponse(regions=list_solar_regions())


@router.post("/solar", response_model=SolarCalcResponse)
async def run_solar_calculator(
    payload: SolarCalcRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> SolarCalcResponse:
    """Run solar PV system sizing, yield, CO2 offset, and financial calculation."""
    outputs, charts = calculate_solar(payload)
    inputs_dict = payload.model_dump(exclude={"save_to_history"})
    calc_id = await _persist_calculation(
        db,
        current_user,
        save_to_history=payload.save_to_history,
        module_type="solar",
        calculator_name="solar_pv_sizing",
        inputs=inputs_dict,
        outputs=outputs.model_dump(),
    )
    return SolarCalcResponse(
        calculation_id=calc_id,
        module_type="solar",
        inputs=inputs_dict,
        outputs=outputs,
        charts=charts,
    )


@router.post("/electrical", response_model=ElectricalCalcResponse)
async def run_electrical_calculator(
    payload: ElectricalCalcRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> ElectricalCalcResponse:
    """Run 3-phase power, cable sizing, PF compensation, and transformer analysis."""
    outputs, charts = calculate_electrical(payload)
    inputs_dict = payload.model_dump(exclude={"save_to_history"})
    calc_id = await _persist_calculation(
        db,
        current_user,
        save_to_history=payload.save_to_history,
        module_type="electrical",
        calculator_name="electrical_power_system",
        inputs=inputs_dict,
        outputs=outputs.model_dump(),
    )
    return ElectricalCalcResponse(
        calculation_id=calc_id,
        module_type="electrical",
        inputs=inputs_dict,
        outputs=outputs,
        charts=charts,
    )


@router.post("/audit", response_model=AuditCalcResponse)
async def run_audit_calculator(
    payload: AuditCalcRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User | None = Depends(get_optional_user),
) -> AuditCalcResponse:
    """Run ISO 50002 building envelope heat loss, SEC, and ECM portfolio calculation."""
    outputs, charts = calculate_audit(payload)
    inputs_dict = payload.model_dump(exclude={"save_to_history"})
    calc_id = await _persist_calculation(
        db,
        current_user,
        save_to_history=payload.save_to_history,
        module_type="audit",
        calculator_name="energy_audit_iso50002",
        inputs=inputs_dict,
        outputs=outputs.model_dump(),
    )
    return AuditCalcResponse(
        calculation_id=calc_id,
        module_type="audit",
        inputs=inputs_dict,
        outputs=outputs,
        charts=charts,
    )


@router.get("/history", response_model=CalculationHistoryListResponse)
async def list_calculation_history(
    module_type: Literal["thermal", "solar", "electrical", "audit"] | None = Query(default=None),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> CalculationHistoryListResponse:
    """List paginated calculation history scoped strictly to the authenticated user."""
    base_filter = [CalculationHistory.user_id == current_user.id]
    if module_type is not None:
        base_filter.append(CalculationHistory.module_type == module_type)

    total_stmt = select(func.count(CalculationHistory.id)).where(*base_filter)
    total = int((await db.execute(total_stmt)).scalar_one() or 0)

    items_stmt = (
        select(CalculationHistory)
        .where(*base_filter)
        .order_by(CalculationHistory.created_at.desc(), CalculationHistory.id.desc())
        .limit(limit)
        .offset(offset)
    )
    records = (await db.execute(items_stmt)).scalars().all()

    return CalculationHistoryListResponse(
        items=[CalculationHistoryItem.model_validate(rec) for rec in records],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get("/history/{calc_id}", response_model=CalculationHistoryItem)
async def get_calculation_history_item(
    calc_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> CalculationHistoryItem:
    """Retrieve a single saved calculation owned by the authenticated user."""
    stmt = select(CalculationHistory).where(
        CalculationHistory.id == calc_id,
        CalculationHistory.user_id == current_user.id,
    )
    record = (await db.execute(stmt)).scalar_one_or_none()
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation history record not found",
        )
    return CalculationHistoryItem.model_validate(record)


@router.delete("/history/{calc_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_calculation_history_item(
    calc_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Response:
    """Delete a saved calculation owned by the authenticated user."""
    stmt = select(CalculationHistory).where(
        CalculationHistory.id == calc_id,
        CalculationHistory.user_id == current_user.id,
    )
    record = (await db.execute(stmt)).scalar_one_or_none()
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation history record not found",
        )
    await db.delete(record)
    await db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

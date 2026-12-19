from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from calculation_factory import CalculationFactory, CalculationType
from database import get_db
from models import Calculation
from schemas import CalculationCreate, CalculationRead, CalculationUpdate

router = APIRouter(prefix="/calculations", tags=["calculations"])


def _compute_result(a: float, b: float, calc_type: CalculationType) -> float:
    if calc_type == CalculationType.DIVIDE and b == 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Division by zero is not allowed.",
        )
    operation = CalculationFactory.create(calc_type)
    return operation.compute(a, b)


@router.get("", response_model=list[CalculationRead])
def list_calculations(db: Session = Depends(get_db)):
    return db.query(Calculation).order_by(Calculation.id).all()


@router.get("/{calc_id}", response_model=CalculationRead)
def get_calculation(calc_id: int, db: Session = Depends(get_db)):
    calc = db.query(Calculation).filter(Calculation.id == calc_id).first()
    if not calc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Calculation not found.")
    return calc


@router.post("", response_model=CalculationRead, status_code=status.HTTP_201_CREATED)
def create_calculation(payload: CalculationCreate, db: Session = Depends(get_db)):
    result = _compute_result(payload.a, payload.b, payload.type)
    calc = Calculation(
        a=payload.a,
        b=payload.b,
        type=payload.type.value,
        result=result,
        user_id=payload.user_id,
    )
    db.add(calc)
    db.commit()
    db.refresh(calc)
    return calc


@router.put("/{calc_id}", response_model=CalculationRead)
@router.patch("/{calc_id}", response_model=CalculationRead)
def update_calculation(
    calc_id: int,
    payload: CalculationUpdate,
    db: Session = Depends(get_db),
):
    calc = db.query(Calculation).filter(Calculation.id == calc_id).first()
    if not calc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Calculation not found.")

    new_a = payload.a if payload.a is not None else calc.a
    new_b = payload.b if payload.b is not None else calc.b
    new_type = payload.type if payload.type is not None else CalculationType(calc.type)

    calc.a = new_a
    calc.b = new_b
    calc.type = new_type.value
    calc.result = _compute_result(new_a, new_b, new_type)

    db.commit()
    db.refresh(calc)
    return calc


@router.delete("/{calc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_calculation(calc_id: int, db: Session = Depends(get_db)):
    calc = db.query(Calculation).filter(Calculation.id == calc_id).first()
    if not calc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Calculation not found.")
    db.delete(calc)
    db.commit()

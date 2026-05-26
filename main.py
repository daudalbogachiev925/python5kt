from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, field_validator
from typing import Literal
from utils import convert_currency, SUPPORTED_CURRENCIES

app = FastAPI(title="Currency Converter API")

CurrencyCode = Literal["USD", "EUR", "RUB", "GBP", "JPY", "CNY"]

class ConversionRequest(BaseModel):
    amount: float = Field(..., ge=0, description="Сумма для конвертации (неотрицательная)")
    from_currency: CurrencyCode
    to_currency: CurrencyCode

    @field_validator('from_currency', 'to_currency')
    @classmethod
    def validate_currency(cls, v):
        if v not in SUPPORTED_CURRENCIES:
            raise ValueError(f"Валюта {v} не поддерживается")
        return v

class ConversionResponse(BaseModel):
    success: bool
    result: float | None = None
    error: str | None = None
    details: dict | None = None

@app.post("/convert", response_model=ConversionResponse)
async def convert(req: ConversionRequest):
    try:
        result = convert_currency(req.amount, req.from_currency, req.to_currency)
        return ConversionResponse(
            success=True,
            result=result,
            details={
                "amount": req.amount,
                "from": req.from_currency,
                "to": req.to_currency,
                "rate": result / req.amount if req.amount > 0 else 0
            }
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@app.get("/currencies")
async def get_currencies():
    return {"currencies": list(SUPPORTED_CURRENCIES)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
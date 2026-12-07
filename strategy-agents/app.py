from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uuid

app = FastAPI(title="AI Trading Strategy Agents API", version="0.1.0")


class TournamentRequest(BaseModel):
    symbols: List[str] = Field(..., description="Asset-class ETF/index symbols")
    start: str = Field(..., description="Start date YYYY-MM-DD")
    end: str = Field(..., description="End date YYYY-MM-DD")
    robustness: bool = Field(True, description="Run the 7-test robustness gate")
    maxStrategies: Optional[int] = Field(None, description="Optional cap on strategies to evaluate")


class StrategySurvivor(BaseModel):
    id: str
    sharpe: float
    oosSharpe: float
    maxDrawdown: float
    metrics: Dict[str, Any] = {}
    currentSignal: Optional[Dict[str, float]] = None


class TournamentResponse(BaseModel):
    runId: str
    survivors: List[StrategySurvivor]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/run-tournament", response_model=TournamentResponse)
def run_tournament(req: TournamentRequest):
    if not req.symbols:
        raise HTTPException(status_code=400, detail="symbols list cannot be empty")

    # TODO: Replace stub with real AI Trading Strategy Agents engine call
    run_id = str(uuid.uuid4())

    survivors = [
        StrategySurvivor(
            id="momentum-equity-stub",
            sharpe=1.35,
            oosSharpe=1.12,
            maxDrawdown=0.19,
            metrics={"calmar": 0.85, "sortino": 1.48},
            currentSignal={"SPY": 0.7, "VEA": 0.3},
        ),
        StrategySurvivor(
            id="mean-reversion-bond-stub",
            sharpe=0.92,
            oosSharpe=0.81,
            maxDrawdown=0.08,
            metrics={"calmar": 1.1, "sortino": 1.05},
            currentSignal={"AGG": 0.6, "BIL": 0.4},
        ),
    ]

    return TournamentResponse(runId=run_id, survivors=survivors)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

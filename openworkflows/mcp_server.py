"""Optional OpenWorkflows local MCP stdio server; no connectivity or file operations."""
from collections import Counter
from statistics import median
from typing import Annotated, Any
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from pydantic import BaseModel, ConfigDict, Field, model_validator
from openworkflows.analysis import dcf, reconcile

server = FastMCP("OpenWorkflows Offline")
READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
Day = Annotated[str, Field(pattern=r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")]
Currency = Annotated[str, Field(pattern=r"^[A-Z]{3}$")]
Label = Annotated[str, Field(min_length=1, max_length=128)]
Num = Annotated[float, Field(ge=-1e15,le=1e15,allow_inf_nan=False)]

class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
class Entry(Input):
    id: Label
    date: Day
    currency: Currency
    amountMinor: Annotated[int, Field(ge=-(10**12), le=10**12)]
    reference: Annotated[str, Field(max_length=128)] = ""
class Period(Input):
    start: Day
    end: Day
class Forecast(Input):
    year: Annotated[int, Field(ge=1,le=9999)]
    ebit: Num
    da: Num
    capex: Num
    nwcChange: Num
    cashTaxes: Num | None = None
    taxRate: Num | None = None

    @model_validator(mode="after")
    def validate_tax_source(self):
        if (self.cashTaxes is None) == (self.taxRate is None):
            raise ValueError("supply exactly one of cashTaxes or taxRate per forecast year")
        return self

class Scenario(Input):
    wacc: Num
    growth: Num
class Model(Scenario):
    currency: Currency
    unit: Label
    valuationDate: Day
    terminalNormalized: bool
    cash: Num | None = None
    debt: Num | None = None
    otherClaims: Num | None = None

@server.tool(annotations=READ, structured_output=True)
def reconcile_transactions(period: Period, dateToleranceDays: Annotated[int, Field(ge=0,le=31)],
                           ledger: Annotated[list[Entry], Field(max_length=100)],
                           bank: Annotated[list[Entry], Field(max_length=100)]) -> dict[str, Any]:
    """Compare provided bank and ledger movement in minor currency units. No postings, payments, or balance verification."""
    result = reconcile({"period":period.model_dump(),"policy":{"dateToleranceDays":dateToleranceDays},
                        "ledger":[i.model_dump() for i in ledger], "bank":[i.model_dump() for i in bank]})
    options = result["ambiguous_candidates"]
    if any(len(ids)>10 for ids in options.values()):
        result["ambiguous_candidate_counts"] = {key:len(ids) for key,ids in options.items()}
        result["ambiguous_candidates"] = {key:ids[:10] for key,ids in options.items()}
        result["limitations"].append("At most ten example IDs shown per ambiguity; counts are complete.")
    return result

@server.tool(annotations=READ, structured_output=True)
def model_dcf(model: Model, forecasts: Annotated[list[Forecast],Field(min_length=1,max_length=30)],
              scenarios: Annotated[list[Scenario],Field(max_length=10)]) -> dict[str, Any]:
    """Calculate an illustrative year-end DCF for supplied assumptions. Not investment advice or an order."""
    return dcf({"model":model.model_dump(exclude_none=True),
                "forecasts":[i.model_dump(exclude_none=True) for i in forecasts],
                "scenarios":[i.model_dump() for i in scenarios]})

Cell = Annotated[str, Field(max_length=128)] | Annotated[int, Field(ge=-(10**15),le=10**15)] | Num | bool | None
Row = Annotated[list[Cell],Field(min_length=1,max_length=20)]

@server.tool(annotations=READ, structured_output=True)
def summarize_table(columns: Annotated[list[Label],Field(min_length=1,max_length=20)],
                    rows: Annotated[list[Row],Field(max_length=200)]) -> dict[str, Any]:
    """Report coverage, type-sensitive duplicates and numeric ranges for supplied rows only; no inferred time grain or causality."""
    if len(set(columns))!=len(columns) or any(not c.strip() for c in columns):
        raise ValueError("use distinct nonblank column names")
    if any(len(row)!=len(columns) for row in rows):
        raise ValueError("each row must match the column count")
    observed = {}
    for i,name in enumerate(columns):
        vals = [row[i] for row in rows if row[i] is not None]
        stats = {"present":len(vals),"missing":len(rows)-len(vals),"min":None,"median":None,"max":None}
        if vals and all(type(v) in (int,float) for v in vals):
            stats.update(min=min(vals),median=median(vals),max=max(vals))
        observed[name]=stats
    counts=Counter(tuple((type(v).__name__,v) for v in row) for row in rows)
    return {"rows":len(rows),"duplicate_rows":sum(count-1 for count in counts.values()),
            "columns":observed,"limitations":["Null is not zero; supplied rows only. No causal inference or freshness validation."],
            "approval_required":True}

if __name__ == "__main__":
    server.run(transport="stdio")

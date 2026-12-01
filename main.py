#!/usr/bin/env python3
"""Growing degree day calculator for daily temperature CSV files."""
import argparse, csv, json, math, sys
from datetime import date
from pathlib import Path

def calculate(rows, base, upper=None):
    if not math.isfinite(base) or (upper is not None and (not math.isfinite(upper) or upper<base)):
        raise ValueError("upper must be finite and greater than or equal to base")
    output=[]; cumulative=0.0
    for line,row in enumerate(rows,2):
        try:
            day=date.fromisoformat(row["date"])
            low=float(row["tmin"]); high=float(row["tmax"])
        except (KeyError,ValueError,TypeError): raise ValueError(f"row {line}: expected ISO date and numeric tmin/tmax")
        if not math.isfinite(low) or not math.isfinite(high) or low>high:
            raise ValueError(f"row {line}: temperatures must be finite and tmin <= tmax")
        capped_low=max(low,base); capped_high=min(high,upper) if upper is not None else high
        gdd=max(0.0,((capped_low+capped_high)/2)-base)
        cumulative+=gdd
        output.append({"date":day.isoformat(),"gdd":round(gdd,4),"cumulative_gdd":round(cumulative,4)})
    return output

def self_test():
    rows=[{"date":"2026-04-01","tmin":"8","tmax":"18"},{"date":"2026-04-02","tmin":"12","tmax":"22"}]
    result=calculate(rows,10)
    assert result[0]["gdd"]==3.0 and result[1]["cumulative_gdd"]==9.0
    print("GrowDegree self-test: OK")

def main():
    ap=argparse.ArgumentParser(description="Calculate daily and cumulative growing degree days.")
    ap.add_argument("file",nargs="?",type=Path); ap.add_argument("--base",type=float,required=False)
    ap.add_argument("--upper",type=float); ap.add_argument("--json",action="store_true"); ap.add_argument("--self-test",action="store_true")
    a=ap.parse_args()
    if a.self_test: self_test(); return 0
    if not a.file or a.base is None: ap.error("CSV file and --base are required")
    try:
        with a.file.open(newline="",encoding="utf-8-sig") as f:
            reader=csv.DictReader(f)
            if not reader.fieldnames or not {"date","tmin","tmax"}.issubset(reader.fieldnames): raise ValueError("CSV needs date,tmin,tmax columns")
            result=calculate(reader,a.base,a.upper)
    except (OSError,UnicodeError,ValueError,csv.Error) as exc: print(exc,file=sys.stderr); return 2
    print(json.dumps(result,indent=2) if a.json else "\\n".join(f"{r['date']}  {r['gdd']:.2f}  cumulative {r['cumulative_gdd']:.2f}" for r in result))
    return 0
if __name__=="__main__": raise SystemExit(main())

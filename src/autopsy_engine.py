import numpy as np
import pandas as pd

def strategy_autopsy(in_sample: dict, out_sample: dict, sensitivity: pd.DataFrame,
                     regime_table: pd.DataFrame, monte_carlo: dict,
                     walk_forward_results: pd.DataFrame, cost_stress: dict | None=None) -> dict:
    findings=[]; risks={}
    degradation=1-(out_sample.get("sharpe",np.nan)/in_sample.get("sharpe",np.nan)) if in_sample.get("sharpe",0)>0 else np.nan
    risks["out_of_sample_degradation"]= _risk(degradation, .5, 1.0)
    if np.isfinite(degradation) and degradation>.5: findings.append("Out-of-sample Sharpe degraded by more than 50%; investigate overfitting.")
    if len(sensitivity):
        sharpe=sensitivity.get("sharpe",pd.Series(dtype=float)).dropna()
        cv=sharpe.std()/abs(sharpe.mean()) if len(sharpe)>1 and sharpe.mean()!=0 else np.nan
        risks["parameter_instability"]=_risk(cv,.5,1.0)
        if np.isfinite(cv) and cv>.5: findings.append("Performance varies substantially across tested parameters.")
    else: risks["parameter_instability"]=50
    dd=abs(out_sample.get("max_drawdown",0))
    risks["drawdown_severity"]=_risk(dd,.2,.5)
    if dd>.3: findings.append("Out-of-sample maximum drawdown exceeds 30%.")
    n=out_sample.get("number_of_trades",0)
    risks["sample_size"]=100 if n<30 else (50 if n<100 else 10)
    if n<100: findings.append(f"Limited out-of-sample trade sample ({n}); estimates may be noisy.")
    risks["monte_carlo_downside"]=_risk(monte_carlo.get("probability_severe_drawdown",np.nan),.1,.3)
    if monte_carlo.get("probability_severe_drawdown",0)>.2: findings.append("Bootstrap simulations show material severe-drawdown risk.")
    if len(walk_forward_results):
        positive=(walk_forward_results["total_return"]>0).mean()
        risks["walk_forward_consistency"]=100*(1-positive)
        if positive<.6: findings.append("Fewer than 60% of walk-forward test windows had positive returns.")
    else: risks["walk_forward_consistency"]=75
    risks["cost_sensitivity"]=_risk((cost_stress or {}).get("return_drop",np.nan),.25,.6)
    score=float(np.clip(100-np.nanmean(list(risks.values())),0,100))
    findings.append("Robustness score is a transparent heuristic, not a probability of future success.")
    return {"robustness_score":score,"risk_scores":risks,"findings":findings,
            "research_recommendations":["Increase out-of-sample sample length.","Test alternate data vendors and execution assumptions.",
            "Review regime concentration and parameter neighborhoods.","Paper trade before any live deployment."]}

def _risk(x,low,high):
    if not np.isfinite(x): return 50.0
    return float(np.clip((x-low)/(high-low)*100,0,100))

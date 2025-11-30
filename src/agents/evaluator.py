import pandas as pd
import numpy as np
class Evaluator:
    def __init__(self, df):
        self.df = df.copy()
    def validate(self, hypotheses):
        results = []
        for h in hypotheses:
            text = h.get("hypothesis","")
            conf = h.get("confidence",0.5)
            evidence = h.get("evidence","")
            score = conf
            if "CTR is low" in text:
                avg_ctr = self.df.ctr.mean()
                if avg_ctr < 0.02:
                    score = min(1.0, score+0.2)
                    evidence = f"avg_ctr={avg_ctr:.4f}"
                else:
                    score = max(0.0, score-0.2)
                    evidence = f"avg_ctr={avg_ctr:.4f}"
            if "Audience fatigue" in text or "impressions" in evidence:
                recent = self.df.sort_values("date").tail(30)
                if len(recent)>1:
                    imp_trend = recent.impressions.pct_change().mean()
                    ctr_trend = recent.ctr.pct_change().mean()
                    if imp_trend>0 and ctr_trend<0:
                        score = min(1.0, score+0.25)
                        evidence = f"imp_trend={imp_trend:.4f},ctr_trend={ctr_trend:.4f}"
                    else:
                        score = max(0.0, score-0.1)
                        evidence = f"imp_trend={imp_trend:.4f},ctr_trend={ctr_trend:.4f}"
            results.append({"hypothesis":text,"confidence":round(float(score),3),"evidence":evidence})
        return results

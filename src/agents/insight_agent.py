import numpy as np
class InsightAgent:
    def generate(self, summary, tasks):
        hyps = []
        avg_ctr = summary["overview"]["avg_ctr"]
        avg_roas = summary["overview"]["avg_roas"]
        if avg_roas < 1.2:
            hyps.append({"hypothesis":"Overall ROAS is low indicating inefficiency in targeting or creatives","confidence":0.6,"evidence":"avg_roas low"})
        if avg_ctr < 0.02:
            hyps.append({"hypothesis":"CTR is low suggesting creative underperformance","confidence":0.7,"evidence":"avg_ctr low"})
        hyps.append({"hypothesis":"Audience fatigue possible if impressions are rising while CTR falls","confidence":0.5,"evidence":"trend_check_needed"})
        return hyps

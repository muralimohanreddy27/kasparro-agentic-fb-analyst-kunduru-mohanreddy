from agents.evaluator import Evaluator
import pandas as pd
def test_evaluator_runs():
    df = pd.read_csv("data/sample_fb_ads.csv", parse_dates=["date"])
    e = Evaluator(df)
    hyps = [{"hypothesis":"CTR is low suggesting creative underperformance","confidence":0.6,"evidence":"avg_ctr low"}]
    out = e.validate(hyps)
    assert isinstance(out, list)

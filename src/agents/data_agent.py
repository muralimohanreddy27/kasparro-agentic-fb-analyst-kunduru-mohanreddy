import pandas as pd
from pathlib import Path
class DataAgent:
    def __init__(self, path):
        p = Path(path)
        if not p.exists():
            p = Path("data/sample_fb_ads.csv")
        self.df = pd.read_csv(p, parse_dates=["date"])
    def summarize(self):
        df = self.df
        overview = {
            "rows": len(df),
            "date_range": [str(df.date.min()), str(df.date.max())],
            "total_spend": float(df.spend.sum()),
            "total_impressions": int(df.impressions.sum()),
            "avg_ctr": float(df.ctr.mean()),
            "avg_roas": float(df.roas.mean())
        }
        top_campaigns = df.groupby("campaign_name").spend.sum().sort_values(ascending=False).head(5).to_dict()
        return {"overview":overview,"top_campaigns":top_campaigns,"summary_markdown":f"Rows: {overview['rows']}, Date range: {overview['date_range'][0]} to {overview['date_range'][1]}, Avg CTR: {overview['avg_ctr']:.4f}, Avg ROAS: {overview['avg_roas']:.2f}"}

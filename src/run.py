import sys
from agents.planner import Planner
from agents.data_agent import DataAgent
from agents.insight_agent import InsightAgent
from agents.evaluator import Evaluator
from agents.creative_generator import CreativeGenerator
from utils.logger import Logger
from pathlib import Path
import yaml, json
cfg = yaml.safe_load(Path("config/config.yaml").read_text())
query = " ".join(sys.argv[1:]) if len(sys.argv)>1 else "Analyze ROAS drop"
logger = Logger("logs/run_logs.json")
planner = Planner()
tasks = planner.plan(query)
data_agent = DataAgent(cfg.get("DATA_CSV","data/sample_fb_ads.csv"))
summary = data_agent.summarize()
insight_agent = InsightAgent()
hypotheses = insight_agent.generate(summary, tasks)
evaluator = Evaluator(data_agent.df)
evaluated = evaluator.validate(hypotheses)
creative_gen = CreativeGenerator()
creatives = creative_gen.generate(data_agent.df)
Path("reports").mkdir(exist_ok=True)
Path("logs").mkdir(exist_ok=True)
Path("reports/insights.json").write_text(json.dumps(evaluated, indent=2))
Path("reports/creatives.json").write_text(json.dumps(creatives, indent=2))
report_md = []
report_md.append("# Report")
report_md.append("## Query")
report_md.append(query)
report_md.append("## Summary")
report_md.append(summary.get('summary_markdown','No summary'))
report_md.append("## Hypotheses")
for h in evaluated:
    report_md.append(f"- {h.get('hypothesis')} (confidence: {h.get('confidence')})")
report_md.append("## Creative Recommendations")
for c in creatives:
    report_md.append(f"- campaign: {c.get('campaign_name')} -> ideas: {', '.join(c.get('ideas',[])[:3])}")
Path("reports/report.md").write_text("\n\n".join(report_md))
logger.info({"event":"run_complete","query":query})
print('Reports written to reports/ folder')

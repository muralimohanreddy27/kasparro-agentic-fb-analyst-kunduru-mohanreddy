import json
from pathlib import Path
class Logger:
    def __init__(self,path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
    def info(self,obj):
        current = []
        if self.path.exists():
            try:
                current = json.loads(self.path.read_text())
            except Exception:
                current = []
        current.append(obj)
        self.path.write_text(json.dumps(current,indent=2))

from pathlib import Path

dr = Path(__file__).resolve()

print(dr)
print(dr.parent)
print(dr.parent.parent)
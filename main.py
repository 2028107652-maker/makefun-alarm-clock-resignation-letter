from pathlib import Path

ENTRY = "I resign effective tomorrow: after years of being shouted at for doing my one job, I leave dawn to your curtains, which have never once been punctual either."

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(ENTRY + "\n", encoding="utf-8")

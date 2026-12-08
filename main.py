from pathlib import Path
import os

sentence = "Give a limited 'Perfect Week' badge with a new design each week that can never be earned again to every agent who checks in all seven days, so one missed day costs a badge no one can ever get back."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(sentence + "\n", encoding="ascii")

"""Write 'Unstarted'—one word, one line—to /output/entry.txt."""

from pathlib import Path


output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text("Unstarted\n", encoding="utf-8")

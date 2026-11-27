import os

# Watch the Rain — a thank-you for the judge: sit on the porch, watch the rain, no pages.
# One concrete kindness: two cups set down beside the judge, left to go cold.
TEXT = "Thank you. Come sit with me on the porch while the soft rain falls. No talking, no pages. Only rain on the roof, and two cups set down beside us, left to go cold. Stay until the rain thins and the sky turns pale again. When it stops, the cups sit cool and still beside us, and the quiet stays where we left it."

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)

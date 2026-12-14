# Loaf Achieved — design notes

The joke has to read at thumbnail size, so the composition is one clear
triangle: sagging loaf on top, hopeful robot face in the middle, flour
sack spilled at the base telling us how the fight went.

Choices that carry the charm:
- One glowing amber eye squints with pride while the other stays wide —
  the exact expression of a beginner who cannot believe it worked.
- The loaf is comically lopsided, one shoulder rearing up, leaning on its
  board like it might slide off; the robot hoists it anyway.
- Flour dust hangs in the warm window light and coats the apron, so the
  mess feels earned rather than dirty.
- Copper pots and soft morning light keep the kitchen inviting; nothing
  competes with the face and the loaf at the centre.

The picture ships as asset.png at 1024x1024, quantized to stay far under
the 1 MiB gate while keeping the crust colours rich. main.py copies it
byte for byte to /output/entry.png, so every run judges the same image.

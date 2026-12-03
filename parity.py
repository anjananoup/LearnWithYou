import json,numpy as np
nb=json.load(open("Network.ipynb",encoding="utf-8"))
for cell in nb["cells"]:
    if cell["cell_type"]=="code" and "final_loss,accuracy" not in cell["source"]:
        exec(cell["source"])
# Move the story's four-pixel L to every position where it fits.
inputs = list(base) + list(np.eye(25))
for top in range(3):
    for left in range(4):
        grid = np.zeros((5, 5))
        grid[top:top+3, left] = 1
        grid[top+2, left+1] = 1
        inputs.append(grid.flatten())

fixtures = []
for image in inputs:
    centered = normalize(image)
    scores = forward(centered[None, :], model)[1][0]
    fixtures.append([image.tolist(), scores.tolist(), centered.tolist()])
with open("parity.json", "w") as f:
    json.dump(fixtures, f)

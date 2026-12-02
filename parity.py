import json,numpy as np
nb=json.load(open("Network.ipynb",encoding="utf-8"))
for cell in nb["cells"]:
    if cell["cell_type"]=="code" and "final_loss,accuracy" not in cell["source"]:
        exec(cell["source"])
fixtures=[]
for a in list(base)+list(np.eye(25)):
    fixtures.append([a.tolist(),forward(normalize(a)[None,:],model)[1][0].tolist()])
json.dump(fixtures,open("parity.json","w"))
import numpy as np, json
r,c = np.indices((5,5))
L = ((c==0)|(r==4)).flatten()
T = ((r==0)|(c==2)).flatten()
X = np.array([L,T], float)
y = np.array([-1.,1.])
w = np.zeros(25)
for step in range(60):
    error = X @ w - y
    w -= 0.05 * X.T @ error
# Check every single-cell change, unseen during training.
checks = []
for row,label in zip(X,y):
    for i in range(25):
        x = row.copy()
        x[i] = 1-x[i]
        score = float(x @ w)
        assert score*label > 0
        checks.append(score)
with open("weights.js","w") as f:
    f.write("const weights="+json.dumps(w.tolist())+";")
with open("checks.json","w") as f:
    json.dump(checks,f)

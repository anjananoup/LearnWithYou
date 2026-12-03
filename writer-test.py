# Exercise the writer-file path without claiming real handwriting results.
import tempfile, os, json
from pathlib import Path
nb=json.loads(Path("Network.ipynb").read_text(encoding="utf-8"))
codes=[cell["source"] for cell in nb["cells"] if cell["cell_type"]=="code"]
root=os.getcwd()
with tempfile.TemporaryDirectory() as tmp:
    os.chdir(tmp)
    try:
        env={}
        exec(codes[0],env)
        for i,group in enumerate(env["groups"]):
            data=[[env["letters"][y],x.tolist()] for x,y in group]
            Path(f"writer{i}.json").write_text(json.dumps(data))
        env={}
        for code in codes:
            if "final_loss,accuracy" not in code: exec(code,env)
        assert len(env["paths"])==3 and Path("model.json").exists()
        records=json.loads(Path("writer0.json").read_text())
        label,pixels=records[0]
        records.append(["B" if label=="A" else "A", pixels])
        Path("writer0.json").write_text(json.dumps(records))
        try:
            exec(codes[0],{})
        except ValueError as error:
            assert "Same drawing labeled both" in str(error)
        else:
            raise AssertionError("Conflicting writer labels were accepted")
        print("Three simulated writers passed; conflicting labels rejected")
    finally:
        os.chdir(root)
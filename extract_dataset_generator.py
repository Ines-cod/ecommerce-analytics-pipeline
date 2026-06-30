import json

with open("dataset_generator_notebook.json", "r", encoding="utf-8") as f:
    notebook = json.load(f)

code = ""

for cell in notebook["cells"]:
    if cell.get("cell_type") == "code":
        code += "".join(cell.get("source", []))
        code += "\n\n"

with open("dataset_generator.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Clean dataset_generator.py created successfully.")
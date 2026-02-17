import json
import re

with open('Heart_Stroke_Prediction.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

code_cells = [c['source'] for c in nb['cells'] if c['cell_type'] == 'code']

print("--- NOTEBOOK ANALYSIS ---")
for i, source in enumerate(code_cells):
    code = "".join(source)
    # Look for drop
    if 'drop' in code:
        print(f"Cell {i} Drop:")
        print(code[:200]) # Limit output
        print("-" * 20)
    
    # Look for feature selection
    if 'X =' in code or 'X=' in code:
        print(f"Cell {i} X Assignment:")
        print(code[:200])
        print("-" * 20)
        
    # Look for heart.csv loading
    if 'read_csv' in code:
        print(f"Cell {i} Read CSV:")
        print(code[:200])
        print("-" * 20)

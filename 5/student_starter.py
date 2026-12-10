"""PP-LAB01 starter. Keep input_helper.py beside this file."""
import json, math, sys
from pathlib import Path
from input_helper import read_finite_float
if len(sys.argv)!=2 or not sys.argv[1].isdigit() or not 1<=int(sys.argv[1])<=30: raise SystemExit("Запуск: python student_starter.py НОМЕР_1_30")
card=json.loads(Path(__file__).with_name("student_variants.json").read_text(encoding="utf-8"))["variants"][int(sys.argv[1])-1]
print("Варіант:",card["number"],card["title"])

values = {}

for spec in card["inputs"]:
    while True:
        value = read_finite_float(
            f"{spec['label']}, {spec['unit']}: "
        )

        if spec["strictly_positive"] and value <= 0:
            print(f"Помилка: {spec['label']} має бути більше за 0.")
            continue

        if value < spec["min"] or value > spec["max"]:
            print(
                f"Помилка: {spec['label']} має бути "
                f"від {spec['min']} до {spec['max']} {spec['unit']}."
            )
            continue

        values[spec["name"]] = value
        break

density = values["mass"] / values["volume"]

print(f"Результат: density = {density:.3f} г/л")



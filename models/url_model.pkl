
import joblib
from pathlib import Path

model_path = Path("models/url_model.pkl")

if not model_path.exists():
    print("ҚАТЕ: url_model.pkl файлы табылмады!")
    raise SystemExit

model = joblib.load(model_path)

print("\n========== NØVA MODEL INSPECTOR ==========")
print("Модель түрі:", type(model))
print("\nМодель ақпараты:")

if isinstance(model, dict):
    print("Файл ішінде сақталған элементтер:")
    for key, value in model.items():
        print(f"\n{key}: {type(value)}")
        print(str(value)[:500])
else:
    print("Модель параметрлері:")

    for attr in ["n_features_in_", "feature_names_in_", "classes_"]:
        if hasattr(model, attr):
            print(f"{attr}: {getattr(model, attr)}")

    if hasattr(model, "steps"):
        print("\nPipeline қадамдары:")
        for name, step in model.steps:
            print(name, "->", type(step))

    if hasattr(model, "get_params"):
        print("\nПараметрлері:")
        print(model.get_params())

print("\n=========================================")

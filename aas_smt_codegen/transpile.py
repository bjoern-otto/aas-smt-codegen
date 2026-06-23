import os
import importlib.util
from pathlib import Path
import inspect
from .annotate import extract_smt_annotation
from yaml import dump

def extract_smt_annotation_from_module(module):
    # TODO: what if there are multiple classes with annotations? For now, we assume only one per file, but we could also return a list of annotations if needed.
    # Iterate only classes defined in that file
    for name, cls in inspect.getmembers(module, inspect.isclass):
        if cls.__module__ == module.__name__:
            try:
                smt_annotation = extract_smt_annotation(cls)
                return smt_annotation
            except TypeError:
                pass  # Not a submodel template, ignore
    raise ValueError(f"No SubmodelTemplateAnnotation found in {module.__name__}")

def load_module_from_path(file_path: Path, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    assert spec is not None, f"Could not load module from {file_path}"
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None, f"No loader found for {file_path}"
    spec.loader.exec_module(module)
    return module

def import_all_modules(root_dir: Path):
    all_annotations = []
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for filename in filenames:
            if filename.endswith(".py") and not filename.startswith("__"):
                full_path = Path(dirpath) / filename
                rel_path = full_path.relative_to(root_dir)
                module_name = rel_path.with_suffix("").as_posix().replace("/", ".")
                module = load_module_from_path(full_path, module_name)
                print(f"Imported: {module_name}")
                annotation = extract_smt_annotation_from_module(module)
                all_annotations.append(annotation)
    return all_annotations

def transpile():
    base_dir = Path(os.path.dirname(os.path.abspath(__file__)))
    root_dir = base_dir / "smts"
    annotations = import_all_modules(root_dir)
    return annotations

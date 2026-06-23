from aas_smt_codegen.annotate import SubmodelTemplateAnnotation
from pathlib import Path
from typing import List, Dict, Any
from jinja2 import Environment, StrictUndefined, Template, FileSystemLoader


def _load_templates(name: str) -> Template:
    _templates_dir = Path(__file__).parent / "templates"
    env = Environment(undefined=StrictUndefined)
    env.loader = FileSystemLoader(_templates_dir)
    with open(_templates_dir / name) as f:
        return env.from_string(f.read())


_template = _load_templates("submodel_template.yaml.jinja")


def convert(annotations: List[SubmodelTemplateAnnotation], target_dir: Path):
    # Copy types.py to output
    types_path = target_dir / "types.py"
    for i in annotations:
        converted = _convert(i)
        output_path = target_dir / f"{i.id_short}.yaml"
        with open(output_path, "w") as f:
            f.write(converted)


def _convert(annotation: SubmodelTemplateAnnotation):
    return _template.render(smt=annotation)

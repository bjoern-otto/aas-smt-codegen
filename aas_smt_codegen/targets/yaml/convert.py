from typing import List, Dict, Any
import yaml
from pathlib import Path

from aas_smt_codegen.annotate import (
    SubmodelTemplateAnnotation,
    SubmodelElementAnnotation,
    PropertyAnnotation,
    MultiLanguagePropertyAnnotation,
    SubmodelElementCollectionAnnotation,
    SubmodelElementListAnnotation,
    FileElementAnnotation,
)
from aas_smt_codegen import aas_types


def convert(annotations: List[SubmodelTemplateAnnotation], target_dir: Path):
    for i in annotations:
        converted = _convert_template(i)
        output_path = target_dir / f"{i.id_short}.yaml"
        with open(output_path, "w") as f:
            yaml.safe_dump(converted, f, sort_keys=False)


def element_to_attrs(element: SubmodelElementAnnotation) -> dict:
    if isinstance(element, PropertyAnnotation):
        return {
            "valueType": element.value_type.value,
            "modelType": "Property",
        }
    elif isinstance(element, MultiLanguagePropertyAnnotation):
        return {
            "modelType": "MultiLanguageProperty",
        }
    elif isinstance(element, FileElementAnnotation):
        return {
            "modelType": "File",
        }
    elif isinstance(element, SubmodelElementCollectionAnnotation):
        return {
            "value": [_convert_element(i) for i in element.sub_elements],
            "modelType": "SubmodelElementCollection"
        }
    elif isinstance(element, SubmodelElementListAnnotation):
        return {
            "typeValueListElement": "SubmodelElementCollection",
            # TODO: valueTypeListElement: xs:string
            "value": [_convert_element(element.sub_elements_annotation)],
            "modelType": "SubmodelElementList"
        }
    else:
        raise Exception(f"Unknown annotation {element}")


def _convert_element(element: SubmodelElementAnnotation) -> dict:
    result: dict = {
        "idShort": element.meta.id_short,
    }

    if element.meta.description:
        result["description"] = [
            {
                "language": "en",
                "text": element.meta.description,
            }
        ]

    result["semanticId"] = {
            "type": "ExternalReference",
            "keys": [{"type": "GlobalReference", "value": element.meta.semantic_id}],
        }

    if element.meta.supplemental_semantic_ids:
        result["supplementalSemanticIds"] = [
            {
                "type": "ExternalReference",
                "keys": [{"type": "GlobalReference", "value": i}],
            }
            for i in element.meta.supplemental_semantic_ids
        ]
    result["qualifiers"] = [
        {
            "semanticId": {
                "type": "ExternalReference",
                "keys": [
                    {
                        "type": "GlobalReference",
                        "value": "https://admin-shell.io/SubmodelTemplates/Cardinality/1/0",
                    }
                ],
            },
            "kind": "TemplateQualifier",
            "type": "SMT/Cardinality",
            "valueType": "xs:string",
            "value": element.cardinality.value,
        }
    ]
    result.update(element_to_attrs(element))

    result["displayName"] = [
        {
            "language": "en",
            "text": element.meta.display_name,
        }
    ]
    return result


def _convert_template(template: SubmodelTemplateAnnotation) -> dict:
    submodel = {
        "idShort": template.id_short,
        "description": [
            {
                "language": "en",
                "text": template.description,
            }
        ],
        "administration": {
            "version": "1",
            "revision": "0",
            "templateId": "https://admin-shell.io/idta-02035-1",
        },
        "id": template.id,
        "kind": "Template",
        "semanticId": {
            "type": "ExternalReference",
            "keys": [{"type": "GlobalReference", "value": template.semantic_id}],
        },
    }
    if template.supplemental_semantic_ids:
        submodel["supplementalSemanticIds"] = [
            {
                "type": "ExternalReference",
                "keys": [{"type": "GlobalReference", "value": i}],
            }
            for i in template.supplemental_semantic_ids
        ]
    submodel["submodelElements"] = [
        _convert_element(i) for i in template.submodel_elements
    ]
    return {"submodels": [submodel]}

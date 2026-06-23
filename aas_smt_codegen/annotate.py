from typing import Any, List, Optional, TypeVar, Union, Tuple
from dataclasses import dataclass, field
from enum import Enum
from abc import ABC
from aas_smt_codegen import aas_types
from collections import OrderedDict

T = TypeVar("T")


class NonEmptyList(List[T]):
    pass


class Cardinality(Enum):
    One = "One"  # T
    ZeroToOne = "ZeroToOne"  # Optional[T]
    ZeroToMany = "ZeroToMany"  # List[T]
    OneToMany = "OneToMany"  # NonEmptyList[T]


class XsdDataTypes(Enum):
    String = "xs:string"
    AnyURI = "xs:anyURI"
    Date = "xs:date"


def invariant(fn):
    def wrapper(cls):
        cls.__invariant__ = fn
        return cls

    return wrapper


@dataclass
class ElementMeta:
    id_short: str
    display_name: str
    semantic_id: str
    supplemental_semantic_ids: List[str]
    description: Optional[str]
    # If the element type is List[T] or NonEmptyList[T] we serialize as follows:
    # - If id_short_prefix is set, as SubmodelElementCollection:
    #   Each member in the list is then assigned an unique id short by adding a counter to the id_short_prefix.
    # - If contains is set, as SubmodelElementList:
    #   Each member in the list then assigned the according description
    id_short_prefix: Optional[str]
    contains: Optional["ElementMeta"]


def element(
    id_short: str,
    display_name: str,
    semantic_id: str,
    supplemental_semantic_ids: List[str],
    description: Optional[str] = None,
    id_short_prefix: Optional[str] = None,
    contains: Optional[ElementMeta] = None,
) -> Any:
    return ElementMeta(
        id_short=id_short,
        display_name=display_name,
        semantic_id=semantic_id,
        description=description,
        supplemental_semantic_ids=supplemental_semantic_ids,
        id_short_prefix=id_short_prefix,
        contains=contains,
    )


@dataclass
class SubmodelElementAnnotation(ABC):
    meta: ElementMeta
    cardinality: Cardinality


@dataclass
class PropertyAnnotation(SubmodelElementAnnotation):
    value_type: XsdDataTypes


@dataclass
class MultiLanguagePropertyAnnotation(SubmodelElementAnnotation):
    pass


@dataclass
class SubmodelElementCollectionAnnotation(SubmodelElementAnnotation):
    sub_elements: List[SubmodelElementAnnotation]


@dataclass
class SubmodelElementListAnnotation(SubmodelElementAnnotation):
    sub_elements_annotation: SubmodelElementAnnotation


@dataclass
class FileElementAnnotation(SubmodelElementAnnotation):
    pass


def _get_cardinality(type_) -> Tuple[Cardinality, type]:
    # TODO: we do not support nested lists
    origin = getattr(type_, "__origin__", None)
    if origin is None:
        return Cardinality.One, type_
    elif origin is list or origin is List:
        return Cardinality.ZeroToMany, type_.__args__[0]
    elif origin is Optional:
        return Cardinality.ZeroToOne, type_.__args__[0]
    elif origin is Union:  # Optional[T] is Union[T, NoneType]
        args = getattr(type_, "__args__", [])
        if len(args) != 2 or type(None) not in args:
            raise ValueError(f"Unsupported type annotation: {type_}")
        return Cardinality.ZeroToOne, [arg for arg in args if arg != type(None)][0]
    elif origin is NonEmptyList:
        return Cardinality.OneToMany, type_.__args__[0]
    elif origin is OrderedDict:
        assert type_.__args__[0] is str
        return Cardinality.One, type_.__args__[1]
    else:
        raise ValueError(f"Unsupported type annotation: {type_}, {origin}")


def extract_smc_annotation(
    meta: ElementMeta, type_: object
) -> SubmodelElementCollectionAnnotation:
    cardinality, actual_type = _get_cardinality(type_)
    result = SubmodelElementCollectionAnnotation(meta, cardinality, [])
    for field_name, field_annotation in actual_type.__annotations__.items():
        meta = getattr(actual_type, field_name)
        assert isinstance(
            meta, ElementMeta
        ), f"Field {field_name} in {actual_type.__name__} is not a FieldInfo"
        result.sub_elements.append(extract_element_annotation(meta, field_annotation))

    return result


_types_to_properties = {
    str: XsdDataTypes.String,
    aas_types.URI: XsdDataTypes.AnyURI,
    aas_types.Date: XsdDataTypes.Date,
}


def extract_element_annotation(
    meta: ElementMeta, type_: type
) -> SubmodelElementAnnotation:
    cardinality, actual_type = _get_cardinality(type_)
    if cardinality in [Cardinality.ZeroToMany, Cardinality.OneToMany]:
        # TODO:
        assert (meta.id_short_prefix is None) != (meta.contains is None)
        if meta.contains is not None:
            # We've got a List[T] or a NonEmptyList[T] and contains is set
            # so we serialize as SML
            return SubmodelElementListAnnotation(
                meta=meta,
                cardinality=cardinality,
                sub_elements_annotation=extract_element_annotation(
                    meta.contains, actual_type
                ),
            )
    else:
        assert (meta.id_short_prefix is None) and (meta.contains is None)
    for t, xsd_type in _types_to_properties.items():
        if actual_type is t:
            return PropertyAnnotation(
                meta,
                cardinality,
                xsd_type,
            )
    if actual_type is aas_types.File:
        return FileElementAnnotation(meta, cardinality)
    elif actual_type is aas_types.MultiLanguageProperty:
        return MultiLanguagePropertyAnnotation(meta, cardinality)
    elif issubclass(actual_type, Enum):
        return PropertyAnnotation(meta, cardinality, XsdDataTypes.String)
    else:
        return extract_smc_annotation(meta, type_)


@dataclass
class SubmodelTemplateAnnotation:
    id: str
    semantic_id: str
    id_short: str
    description: str
    supplemental_semantic_ids: List[str]
    submodel_elements: List[SubmodelElementAnnotation] = field(default_factory=list)


def extract_smt_annotation(cls: type):
    try:
        id_ = getattr(cls, "__id__")
    except AttributeError:
        raise TypeError("Not a submodel template (missing __id__)")
    semantic_id = getattr(cls, "__semantic_id__")
    id_short = getattr(cls, "__id_short__")
    description = getattr(cls, "__description__")
    supplemental_semantic_ids = getattr(cls, "__supplemental_semantic_ids__", [])
    annotation = SubmodelTemplateAnnotation(
        id=id_,
        semantic_id=semantic_id,
        id_short=id_short,
        description=description,
        supplemental_semantic_ids=supplemental_semantic_ids,
    )
    for field_name, field_annotation in cls.__annotations__.items():
        meta = getattr(cls, field_name)
        assert isinstance(
            meta, ElementMeta
        ), f"Field {field_name} in {cls.__name__} is not a ElementInfo"
        annotation.submodel_elements.append(
            extract_element_annotation(meta, field_annotation)
        )
    return annotation

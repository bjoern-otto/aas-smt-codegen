from pathlib import Path

from .transpile import transpile
from argparse import ArgumentParser

from aas_smt_codegen.targets.yaml import convert as yaml_convert

converters = {
    "yaml": yaml_convert.convert,
}

def main():
    parser = ArgumentParser(description="Transpile AAS Submodel Templates to target formats")
    parser.add_argument("--target", choices=converters.keys(), required=True, help="Target format to convert to")
    parser.add_argument("--output-dir", type=str, required=True, help="Directory to output converted files")
    args = parser.parse_args()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    all_annotations = transpile()

    converter = converters[args.target]
    converter(all_annotations, output_dir)

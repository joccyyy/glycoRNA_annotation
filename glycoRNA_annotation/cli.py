import argparse
import os
from glycoRNA_annotation.core import annotate

BASE = os.path.dirname(os.path.abspath(__file__))

DEFAULT_GLYCO = os.path.join(BASE, "../data/glycoRNADBRNA.bed")
DEFAULT_RNA = os.path.join(BASE, "../data/homo_sapiens.GRCh38_gff5.bed")


def main():
    parser = argparse.ArgumentParser(
        description="glycoRNA annotation pipeline"
    )

    parser.add_argument("-i", "--input", required=True, help="input BED")
    parser.add_argument("-g", "--glyco", default=DEFAULT_GLYCO)
    parser.add_argument("-r", "--rna", default=DEFAULT_RNA)
    parser.add_argument("-o", "--out_prefix", default="result")

    args = parser.parse_args()

    annotate(args.input, args.glyco, args.rna, args.out_prefix)


if __name__ == "__main__":
    main()
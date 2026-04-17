import argparse
from collections import defaultdict
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DEFAULT_GLYCO = os.path.join(BASE_DIR, "data/glycoRNADBRNA.bed")
DEFAULT_RNA = os.path.join(BASE_DIR, "data/homo_sapiens.GRCh38_gff5.bed")

# -----------------------------
# 读取BED
# -----------------------------
def read_bed(file):
    data = []
    with open(file, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip() == "" or line.startswith("#"):
                continue
            cols = line.rstrip("\n").split("\t")
            data.append(cols)
    return data


# -----------------------------
# 建索引（按染色体）
# -----------------------------
def build_index(records):
    idx = defaultdict(list)

    for row in records:
        chrom = row[0]
        start = int(row[1])
        end = int(row[2])

        strand = "."
        if len(row) >= 6:
            strand = row[5]
        elif len(row) >= 3:
            strand = row[2]

        idx[chrom].append((start, end, strand, row))

    return idx


# -----------------------------
# 判断区间是否重叠
# -----------------------------
def overlap(a1, a2, b1, b2):
    return max(a1, b1) < min(a2, b2)


# -----------------------------
# 查询单条记录
# -----------------------------
def intersect_one(query, db_index, strand_specific=True):
    chrom = query[0]
    qstart = int(query[1])
    qend = int(query[2])

    qstrand = "."
    if len(query) >= 6:
        qstrand = query[5]

    hits = []

    if chrom not in db_index:
        return hits

    for start, end, strand, row in db_index[chrom]:

        # 链方向限制
        if strand_specific:
            if qstrand != "." and strand != ".":
                if qstrand != strand:
                    continue

        if overlap(qstart, qend, start, end):
            hits.append(row)

    return hits


# -----------------------------
# 主流程
# -----------------------------
def annotate(query_file, glyco_file, rna_file, prefix):

    querys = read_bed(query_file)
    glyco = read_bed(glyco_file)
    rna = read_bed(rna_file)

    glyco_idx = build_index(glyco)
    rna_idx = build_index(rna)

    out_glyco = open(prefix + ".glyco.bed", "w", encoding="utf-8")
    out_rna = open(prefix + ".rna.bed", "w", encoding="utf-8")
    out_un = open(prefix + ".unmatched.bed", "w", encoding="utf-8")

    for q in querys:

        # 先查 glyco
        hits = intersect_one(q, glyco_idx, strand_specific=True)

        if hits:
            for h in hits:
                out_glyco.write("\t".join(q + h) + "\n")
            continue

        # 再查 RNA 注释
        hits = intersect_one(q, rna_idx, strand_specific=True)

        if hits:
            for h in hits:
                out_rna.write("\t".join(q + h) + "\n")
            continue

        # 都没有
        out_un.write("\t".join(q) + "\n")

    out_glyco.close()
    out_rna.close()
    out_un.close()


# -----------------------------
# main
# -----------------------------
if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("-i", "--input", required=True, help="输入BED文件")

    parser.add_argument(
        "-g", "--glyco",
        default=DEFAULT_GLYCO,
        help="glycoRNA数据库（默认内置）"
    )

    parser.add_argument(
        "-r", "--rna",
        default=DEFAULT_RNA,
        help="RNA注释数据库（默认内置）"
    )

    parser.add_argument(
        "-o", "--out_prefix",
        default="result",
        help="输出前缀"
    )

    args = parser.parse_args()

    annotate(
        args.input,
        args.glyco,
        args.rna,
        args.out_prefix
    )
import os
from collections import defaultdict

def read_bed(file):
    data = []
    with open(file) as f:
        for line in f:
            if line.strip() == "" or line.startswith("#"):
                continue
            data.append(line.strip().split("\t"))
    return data


def build_index(records):
    idx = defaultdict(list)
    for r in records:
        chrom = r[0]
        start = int(r[1])
        end = int(r[2])
        strand = r[5] if len(r) >= 6 else "."
        idx[chrom].append((start, end, strand, r))
    return idx


def overlap(a, b, c, d):
    return max(a, c) < min(b, d)


def query_one(q, idx, strand_specific=True):
    chrom = q[0]
    qstart, qend = int(q[1]), int(q[2])
    qstrand = q[5] if len(q) >= 6 else "."

    hits = []
    if chrom not in idx:
        return hits

    for s, e, strand, row in idx[chrom]:
        if strand_specific and qstrand != "." and strand != ".":
            if qstrand != strand:
                continue
        if overlap(qstart, qend, s, e):
            hits.append(row)

    return hits


def annotate(query_file, glyco_file, rna_file, prefix):

    query = read_bed(query_file)
    glyco = build_index(read_bed(glyco_file))
    rna = build_index(read_bed(rna_file))


    out_g = open(os.path.join("results", prefix + ".glyco.tsv"), "w")
    out_r = open(os.path.join("results", prefix + ".rna.tsv"), "w")
    out_u = open(os.path.join("results", prefix + ".unmatched.bed"), "w")

    for q in query:

        hits = query_one(q, glyco)

        if hits:
            for h in hits:
                out_g.write("\t".join(q + h) + "\n")
            continue

        hits = query_one(q, rna)

        if hits:
            for h in hits:
                out_r.write("\t".join(q + h) + "\n")
            continue

        out_u.write("\t".join(q) + "\n")

    out_g.close()
    out_r.close()
    out_u.close()
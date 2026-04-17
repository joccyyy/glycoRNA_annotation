# 🧬 glycoRNA_annotation

**glycoRNA_annotation** is a lightweight command-line tool for annotating genomic BED regions against a glycoRNA reference database and a general RNA annotation database.

It is designed for:

- glycoRNA annotation  

- glycoRNA annotation 
- queried RNAs are already included in GlycoRNADB  
- annotating RNAs not found in GlycoRNADB

---

# 📦 Project Structure

```text
glycoRNA_annotation/
│
├── glycoRNA_annotation/
│   ├── __init__.py
│   ├── cli.py
│   └── core.py
│
├── data/
│   ├── glycoRNADBRNA.bed
│   └── homo_sapiens.GRCh38_gff5.bed
│
├── examples/
│   └── test_input.bed
│
├── setup.py
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```
---


#  Installation
Option 1: Download from GitHub (Recommended)
```text
git clone https://github.com/yourname/glycoRNA_annotation.git
cd glycoRNA_annotation
pip install -e .
```

Option 2: Direct install from GitHub
```text
pip install git+https://github.com/yourname/glycoRNA_annotation.git
```

🔍 Check Installation

After installation:
```text
glycoRNA_annotation --help
```
---

# Example Usage
✅ Example 1: Run built-in test data
```text
glycoRNA_annotation -i examples/test_input.bed
```
This automatically uses:
```text
data/glycoRNADBRNA.bed
data/homo_sapiens.GRCh38_gff5.bed
```
Output:
```text
result.glyco.tsv
result.rna.tsv
result.unmatched.bed
```

✅ Example 2: Use your own BED file
```text
glycoRNA_annotation -i my_glycoRNA.bed
```
✅ Example 3: Specify output prefix
```
glycoRNA_annotation -i my_glycoRNA.bed -o sample1
```
Output:
```text
sample1.glyco.tsv
sample1.rna.tsv
sample1.unmatched.bed
```
---

# 📥 Input Format

Standard BED format.

Minimum 3 columns:
```text
chrom   start   end
```
Recommended 6 columns:
```text
chrom   start   end   name   score   strand
```
Example:
```text
chr1    11870   11950   peak1   100   +
chr1    14400   14500   peak2   80    +
chr2    50000   50100   peak3   60    -
```
# 📤 Output Files

The program generates three result files.

1️⃣ glycoRNA matched regions
```text
result.glyco.tsv
```
Contains: Input BED row 、Matching glycoRNA annotation row


2️⃣ RNA annotation matched regions
```text
result.rna.tsv
```
Contains: Input BED row 、Matching RNA annotation row

3️⃣ Unannotated regions
```text
result.unmatched.bed
```
Contains regions not matched to any database.



# Workflow

The tool performs:

Read BED input file
Compare against glycoRNA database first
Unmatched records compare against RNA annotation database
Remaining records saved as unmatched
Strand-specific overlap matching



# Requirements
Python >= 3.7



# 🧑‍💻 Author
Chuxin Zheng

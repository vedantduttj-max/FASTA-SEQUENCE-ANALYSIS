
from Bio import SeqIO
from collections import Counter
import pandas as pd
import sys

input_file = sys.argv[1]

results = []

for record in SeqIO.parse(input_file, "fasta"):
    sequence = str(record.seq).upper()
    counts = Counter(sequence)

    A = counts.get("A", 0)
    T = counts.get("T", 0)
    G = counts.get("G", 0)
    C = counts.get("C", 0)

    length = len(sequence)
    valid = A + T + G + C

    gc = (G + C) / valid * 100 if valid else 0

    results.append({
        "Sequence_ID": record.id,
        "Length": length,
        "GC_Content_Percentage": round(gc, 2),
        "A": A,
        "T": T,
        "G": G,
        "C": C
    })

if not results:
    raise ValueError("No FASTA sequences found.")

df = pd.DataFrame(results)
df.to_csv("sequence_analysis.csv", index=False)

print(df)
print("Analysis completed successfully!")

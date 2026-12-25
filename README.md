# FASTA Sequence Analysis Using Biopython

## Project Overview
This project performs basic DNA sequence analysis using Python and Biopython. It reads sequences from a FASTA file and calculates their length, GC content and nucleotide composition.

## Objectives
- Parse FASTA files automatically using Biopython.
- Calculate the length of each sequence.
- Calculate GC content percentage.
- Calculate A, T, G and C nucleotide composition.
- Export results into a CSV file.

## Dataset
A public DNA sequence dataset downloaded from NCBI.

## Technologies Used
- Python
- Biopython
- Pandas
- Google Colab

## How to Run

Install the required libraries:

`pip install biopython pandas`

Run the script:

`python fasta_analysis.py sequence.fasta`

Replace sequence.fasta with the name of your FASTA file.

## Output
The program generates `sequence_analysis.csv`, containing sequence IDs, lengths, GC content and nucleotide counts.

## Conclusion
This project demonstrates automated FASTA parsing and basic sequence analysis using Python and Biopython.
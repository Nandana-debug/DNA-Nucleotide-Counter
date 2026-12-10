
# DNA Nucleotide Counter
# Aim: Count A, T, G and C in a DNA sequence.

# Step 1: Accept DNA sequence from the user
dna_sequence = input("Enter a DNA sequence: ")

# Step 2: Convert sequence to uppercase
dna_sequence = dna_sequence.upper()

# Step 3: Remove spaces
dna_sequence = dna_sequence.replace(" ", "")

# Step 4: Check whether the sequence is valid
if len(dna_sequence) == 0:
    print("Error: DNA sequence cannot be empty.")

elif any(base not in "ATGC" for base in dna_sequence):
    print("Error: Invalid DNA sequence. Use only A, T, G and C.")

else:
    # Step 5: Count each nucleotide
    count_A = dna_sequence.count("A")
    count_T = dna_sequence.count("T")
    count_G = dna_sequence.count("G")
    count_C = dna_sequence.count("C")

    # Step 6: Display nucleotide counts
    print("\nDNA Nucleotide Count")
    print("--------------------")
    print("Adenine (A):", count_A)
    print("Thymine (T):", count_T)
    print("Guanine (G):", count_G)
    print("Cytosine (C):", count_C)

    # Step 7: Display total sequence length
    print("Total nucleotides:", len(dna_sequence))

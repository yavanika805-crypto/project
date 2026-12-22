
def read_fasta(filename):
    sequences = {}
    sequence_id = None

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                sequence_id = line[1:]
                sequences[sequence_id] = ""
            elif sequence_id is not None:
                sequences[sequence_id] += line.upper()

    return sequences


def analyse_sequence(sequence):
    length = len(sequence)

    A = sequence.count("A")
    T = sequence.count("T")
    G = sequence.count("G")
    C = sequence.count("C")
    N = sequence.count("N")

    valid_bases = A + T + G + C

    gc_content = ((G + C) / valid_bases) * 100 if valid_bases > 0 else 0

    composition = {"A": A, "T": T, "G": G, "C": C, "N": N}

    return length, gc_content, composition


filename = input("Enter FASTA filename: ")

sequences = read_fasta(filename)

with open("output.txt", "w") as output:
    for sequence_id, sequence in sequences.items():

        length, gc, composition = analyse_sequence(sequence)

        result = (
            f"\nSequence ID: {sequence_id}\n"
            f"Length: {length}\n"
            f"GC Content: {gc:.2f}%\n"
            f"Nucleotide Composition: {composition}\n"
        )

        print(result)
        output.write(result)

print("\nAnalysis completed!")
print("Results saved in output.txt")

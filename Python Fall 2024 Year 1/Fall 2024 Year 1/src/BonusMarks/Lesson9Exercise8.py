#Baha Imran
#100976804

genome = input("Enter a genome string: ")

genes = []
start = genome.find("ATG")

while start != -1:
    end_positions = [genome.find(substring, start + 3) for substring in ("TAG", "TAA", "TGA")]

    end = -1
    for pos in end_positions:
        if pos != -1 and (end == -1 or pos < end):
            end = pos

    if end != -1:
        gene = genome[start + 3:end]

        if len(gene) % 3 == 0 and all(substring not in gene for substring in ("ATG", "TAG", "TAA", "TGA")):
            genes.append(gene)

        start = genome.find("ATG", end)
    else:
        break
    
if genes:
    for gene in genes:
        print(gene)
else:
    print("No gene is found")

import re
from collections import defaultdict

def gather_annot(file):
    annotation = defaultdict(list)

    with open(file, "r") as f:
        for line in f:
            if line.startswith("#"):
                continue
            re_line = re.split(r'\t+', line.rstrip('\t'))
            annotation[re_line[2]].append((re_line[3],re_line[4]))

    return annotation

def gather_core_list(file):
    cores = []

    with open(file, 'r') as f:
        for line in f:
            seq_upper = line.strip().upper()
            if not seq_upper:
                continue
            core_a = seq_upper[:-1]
            core_b = seq_upper[1:]
            cores.append(core_a)
            cores.append(core_b)

    return cores

def gather_core_positions(chromo, cores):
    positions = []
    
    chromol = len(chromo)
    pos = 0

    for core in cores:
        corel = len(core)
        while pos <= chromol and pos + corel <= chromol:
            window = chromo[pos:pos+corel-1]
            print(window)
            pos += corel
    return 1

def analyze_genome(file, cores):

    with open(file, "r") as f:
        chromo = ""

        # PROCESS FILE
        for line in f:
            if line.startswith(">"):
                if chromo != "":
                    gather_core_positions(chromo, cores)
                seqid = line.split()[0]
                chromo = ""
                continue
            line = line.upper()
            if line.endswith("\n"):
                line = line[:-1]
            chromo = chromo + line


    return False

def main():
    file = "data/genomic.gff"
    genome = "data/scerevisiae.fna"
    maws = "data/maws_fake"

    annotation = gather_annot(file)
    cores = gather_core_list(maws)
    positions = analyze_genome(genome, cores)

if __name__ == '__main__':
    main()

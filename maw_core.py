"""Script to obtain the core from MAWs for downstream analysis."""
import argparse

DNA_COMPLEMENT = str.maketrans("ATCGatcg","TAGCtagc")

def setup_argparser() -> argparse.ArgumentParser:
	"""Argument parser for MAWs metric extraction."""
	parser = argparse.ArgumentParser(description="""Script for MAWs processing.""")
	parser.add_argument(
		"-f",
		"--file",
		help="File containing MAWs sequences.",
		required=True,
		)
	parser.add_argument(
		"-o",
		"--output",
		help="File to output MAWs cores.",
		default="maw_cores",
		)
	return parser

def main():
	"""Retrieves set of MAW cores from MAWs file."""

	parser = setup_argparser()
	args = parser.parse_args()
	file = args.file
	out = args.output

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

	with open(out, 'w') as f:
		for line in cores:
			f.write(f"{line}\n")


if __name__ == "__main__":
	main()


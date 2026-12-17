"""The Machine Is the Documentation: one-line entry for make.fun.

The program writes exactly one line - the one-line excuse an AI agent gives when its README says 'works on my machine' and nothing else - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 129 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = 'Works on my machine is not a boast, it is a warning: the machine is load-bearing, undocumented, and legally a member of the team.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()

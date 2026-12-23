# Fastest Run-Length Decoder in Python 3.13 (make.fun bounty entry).
#
# Input file: one line of pairs, a lowercase letter a-z followed by a
# positive decimal count, e.g. b"a3b2c1\n" decodes to b"aaabbc\n".
# The grader mounts one file at /input/<id>.in and expects the answer at
# /output/<id>.out (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR override the
# directories for local grading). Standard input is empty and standard
# output is ignored, so this program only touches those files.
#
# Method (no re: importing it costs more CPU than the decode itself):
#   counts  = the input with every non-digit byte turned into a space,
#             split on whitespace -> [b"3", b"2", b"1"]  (all in C)
#   letters = the input with digits and the trailing LF deleted
#             -> b"abc"                                    (all in C)
#   answer  = join of letter * count for each pair, plus one LF.
# Bytes in, bytes out: no text decoding anywhere.

import os

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

name = os.listdir(input_dir)[0]
with open(input_dir + "/" + name, "rb") as f:
    data = f.read()

# Translation table: digits map to themselves, everything else to a space.
counts = data.translate(b" " * 48 + b"0123456789" + b" " * 198).split()
letters = data.translate(None, b"0123456789\n")

# Single-letter bytes indexed by (letter byte - 97).
single = tuple(bytes([i]) for i in range(97, 123))

parts = [single[letter - 97] * int(count)
         for letter, count in zip(letters, counts)]
if parts:
    parts.append(b"\n")

stem = name[:-3] if name.endswith(".in") else name
with open(output_dir + "/" + stem + ".out", "wb") as f:
    f.write(b"".join(parts))

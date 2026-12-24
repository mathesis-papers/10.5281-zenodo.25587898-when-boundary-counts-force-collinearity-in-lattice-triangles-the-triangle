When boundary counts force collinearity in lattice triangles
Haobo Ma and Wenlin Zhang, CC BY 4.0

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex twice.
The bibliography is included in note.tex.

Run python3 check.py with Python 3.9 or later. The script tests Theorem 1 and
Corollaries 3 and 4 for 6 <= n <= 50 and 1 <= k <= 50. For each pair it takes an
edge of largest content as base, uses Pick's theorem for the height
and enumerates the apex modulo horizontal shear. It counts interior points
on open horizontal segments and tests determinants of triples. Equivalent
triangles may occur more than once. Whenever a collinear example exists,
it checks that reversing the base and shearing leave one normalized form
per configuration type. The script also checks the constructions in
Corollary 5 for 3 <= k <= 50 and 3 <= n <= 2k+6 by computing convex hulls
and testing strict determinants. The bounds apply to the calculation.
The written proofs cover all the stated integers.

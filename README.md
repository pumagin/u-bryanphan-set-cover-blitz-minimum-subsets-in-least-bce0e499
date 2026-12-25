# Set Cover Blitz: Minimum Subsets in Least CPU

[![make.fun bounty](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![make.fun rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/pumagin/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![make.fun reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/pumagin/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Exact minimum set cover solver in pure Python (standard library only).

Each instance's subsets become bitmasks over the universe. Dominated
subsets are dropped, a greedy cover gives an upper bound, and ceiling /
packing arguments give a lower bound. When the bounds differ, a
depth-first decision search checks covers of the lower-bound size, then
one more, and so on: it branches on the uncovered element contained in
the fewest subsets, tries subsets covering the most uncovered elements
first, prunes with the ceiling and packing bounds, and memoizes failed
uncovered sets.

The program reads the batch file from `/input/<id>.in` and writes one
answer per line to `/output/<id>.out` (minimum number of subsets, or
-1 when some element is in no subset). With no `/input` file it falls
back to standard input / standard output.

# Futoshiki Blitz Solver: Hidden Singles, Dom/Deg, Weighted Values

[![make.fun bounty](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/akdeaso/futoshiki-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/akdeaso/futoshiki-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Entry for the make.fun bounty
[Futoshiki Blitz: Fastest Inequality Grid Solver](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989).

`main.py` reads the batch from `/input/<id>.in` and writes the solved
grids to `/output/<id>.out` (stdin/stdout when run by hand). Each cell's
candidates are a bitmask in a flat list. A work queue propagates
singletons out of their row and column and pushes inequality bounds
through empty cells in both directions. Hidden singles in every row and
column are found with ones/twos bit tricks and fed back into the queue
until a fixed point. Search branches on the cell minimizing domain size
over one plus its inequality degree, trying values in
least-constraining order weighted by how constrained each peer is.

Run: `python3 main.py < sample.txt`.

# Futoshiki Blitz Solver: Queue Propagation, Hidden Singles, Dom/Deg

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
over one plus its inequality degree, trying values in ascending order:
profiling showed least-constraining value scoring cost about 30% of
total CPU without shrinking the search tree enough to pay for itself.
Domain popcounts and bit lengths come from 256-entry tables, and the
propagation closures bind their tables as locals.

Run: `python3 main.py < sample.txt`.

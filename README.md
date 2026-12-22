# jump-game-greedy

Determining whether the last index of an array is reachable from
the first, where each element gives the maximum jump length from
that position, built entirely from scratch via a single greedy
left-to-right scan.

## Decisions worth knowing

- **A single running value, `farthest_reachable`, tracks the
  farthest index reachable using any combination of jumps made so
  far** - no array of per-index results, no graph, no recursion;
  just one number updated as the scan proceeds.
- **If the current index `i` is already beyond
  `farthest_reachable`, the rest of the array is unreachable, and
  the scan can stop immediately** - no sequence of jumps from any
  earlier index could possibly have reached this far, since
  `farthest_reachable` already represents the best any of them
  could do.
- **Which specific earlier index achieved the farthest reach is
  irrelevant - only the value itself matters** - this is what
  makes the greedy approach valid: from the farthest reachable
  point, every index up to it is already known to be reachable
  too, so there is never a reason to "remember" how exactly that
  farthest point was reached.

## Usage

```python
from jump_game_greedy import can_reach_last_index

can_reach_last_index([2, 3, 1, 1, 4])  # True
can_reach_last_index([3, 2, 1, 0, 4])  # False (the 0 at index 3 strands the scan)
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a platformer-level-
reachability-checking scenario, a dead-stretch case, degenerate
cases (empty array, single element), and 150 random arrays
matched against an independent BFS-based reachability search that
explicitly explores every reachable index.

- `test_many_random_arrays_match_an_independent_bfs_search` is the
  strongest available correctness check - confirming the O(n)
  single-pass greedy scan agrees with exhaustively exploring every
  reachable index via BFS, across many random arrays.

## Known limitations

- Only answers whether the last index is reachable at all; it does
  not return the actual sequence of jumps or the minimum number of
  jumps needed (the related "Jump Game II" problem, which this
  project does not implement).
- Assumes every value in the input is a non-negative jump
  distance; a negative value is not validated and would simply
  never extend `farthest_reachable` beyond the current index.

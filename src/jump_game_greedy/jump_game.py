"""Determining whether the last index of an array is reachable
from the first, where each element gives the maximum jump length
from that position, built from scratch via a single greedy
left-to-right scan - tracking the farthest index reachable so far
is enough, without ever needing to explore every possible
sequence of jumps."""

from __future__ import annotations

__all__ = ["can_reach_last_index"]


def can_reach_last_index(max_jumps: list[int]) -> bool:
    """Returns whether, starting at index `0`, the last index of
    `max_jumps` can be reached, where `max_jumps[i]` is the
    farthest a single jump from index `i` can advance.

    A single running value, `farthest_reachable`, tracks the
    farthest index reachable using any combination of jumps made
    so far. At each index `i` (scanned left to right), if `i` is
    already beyond `farthest_reachable`, no sequence of jumps
    could ever have reached this index, so the rest of the array
    is unreachable and the scan can stop immediately. Otherwise,
    `farthest_reachable` is updated to the larger of its current
    value and `i + max_jumps[i]` - the farthest this particular
    index's own jump could reach. This greedy approach works
    because only the single best (farthest) reach achieved by any
    index processed so far ever matters for future decisions; which
    specific index achieved that reach is irrelevant, since from
    the farthest point, every index up to it is also already known
    to be reachable.
    """
    farthest_reachable = 0

    for i, jump in enumerate(max_jumps):
        if i > farthest_reachable:
            return False

        farthest_reachable = max(farthest_reachable, i + jump)

    return True

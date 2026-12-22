import random

from jump_game_greedy import can_reach_last_index


def _brute_force_bfs(max_jumps):
    n = len(max_jumps)
    if n <= 1:
        return True

    reachable = {0}
    frontier = [0]
    while frontier:
        next_frontier = []
        for index in frontier:
            for step in range(1, max_jumps[index] + 1):
                neighbor = index + step
                if neighbor < n and neighbor not in reachable:
                    reachable.add(neighbor)
                    next_frontier.append(neighbor)
        frontier = next_frontier

    return (n - 1) in reachable


class TestCanReachLastIndex:
    def test_a_classic_reachable_example(self):
        assert can_reach_last_index([2, 3, 1, 1, 4]) is True

    def test_a_classic_unreachable_example(self):
        assert can_reach_last_index([3, 2, 1, 0, 4]) is False

    def test_a_single_element_is_trivially_reachable(self):
        assert can_reach_last_index([0]) is True

    def test_a_zero_in_the_middle_can_strand_the_scan(self):
        assert can_reach_last_index([1, 0, 1, 0]) is False

    def test_an_empty_array(self):
        assert can_reach_last_index([]) is True

    def test_every_element_is_zero_except_reaching_the_end_directly(self):
        assert can_reach_last_index([0, 0, 0]) is False


class TestRandomStressAgainstBfsReachability:
    def test_many_random_arrays_match_an_independent_bfs_search(self):
        """The core correctness property: the single-pass greedy
        max-reach scan must agree with an independent BFS search
        that explicitly explores every reachable index via every
        possible jump length, across many random arrays."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 10)
            max_jumps = [rng.randint(0, 4) for _ in range(n)]
            assert can_reach_last_index(max_jumps) == _brute_force_bfs(max_jumps)

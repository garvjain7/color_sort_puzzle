class PuzzleEngine:
    @staticmethod
    def is_valid_move(puzzle, src, dest):
        stacks = puzzle.stacks

        if not stacks[src]:
            return False

        if len(stacks[dest]) >= puzzle.capacity:
            return False

        if puzzle.is_stack_solved(stacks[src]):
            return False

        if not stacks[dest]:
            return True

        return stacks[src][-1] == stacks[dest][-1]

    @staticmethod
    def apply_move(puzzle, src, dest):
        color = puzzle.stacks[src].pop()
        puzzle.stacks[dest].append(color)

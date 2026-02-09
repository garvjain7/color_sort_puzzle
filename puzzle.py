import copy

class Puzzle:
    def __init__(self, stacks, capacity):
        self.capacity = capacity
        self.stacks = stacks  # list of lists

    def clone(self):
        return Puzzle(copy.deepcopy(self.stacks), self.capacity)

    def is_stack_solved(self, stack):
        return len(stack) == self.capacity and len(set(stack)) == 1

    def is_solved(self):
        for stack in self.stacks:
            if stack and not self.is_stack_solved(stack):
                return False
        return True
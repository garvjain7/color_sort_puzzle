import uuid

class Session:
    def __init__(self):
        self.puzzles = {}        # puzzle_id -> Puzzle
        self.order = []          # preserve creation order

    def add_puzzle(self, puzzle):
        pid = uuid.uuid4().hex   # opaque ID
        self.puzzles[pid] = puzzle
        self.order.append(pid)

    def get_puzzle_by_index(self, index):
        pid = self.order[index]
        return self.puzzles[pid]

    def puzzle_count(self):
        return len(self.order)

    def clear(self):
        self.puzzles.clear()
        self.order.clear()

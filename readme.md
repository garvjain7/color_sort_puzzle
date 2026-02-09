# 🎨 Color Sort Puzzle (Terminal-Based)

A terminal-based **Color Sort Puzzle game** implemented in Python using clean object-oriented design and core data-structures-and-algorithms principles.

The system supports playing default puzzles, creating custom puzzles, and solving them within a single session. All data is **session-scoped** and automatically discarded when the session ends.

---

## 🚀 Features

* **Terminal-only interface** (no GUI, no files)

* Main menu with:

  * **Create Puzzle**
  * **Solve Puzzle**
  * **Exit**

* **Puzzle Creation**

  * User inputs:

    * Number of stacks
    * Capacity of each stack
    * Colors for each stack (space-separated)
  * One or more stacks may be empty
  * Shows how many puzzles the user has already created

* **Puzzle Solving**

  * Solve:

    * Default puzzle
    * Any user-created puzzle (selection prompted)
  * Same solving rules for all puzzles

* **Game Rules**

  * Only the **top color** of a stack can be moved
  * A move is valid if:

    * Source stack is not empty
    * Destination stack is not full
    * Empty destination stack accepts any color
    * Non-empty destination stack accepts only the same top color
    * A fully solved stack cannot be used as a source

* **Robust Input Handling**

  * Invalid inputs never crash the program
  * User is re-prompted for the **same input** until valid
  * Examples handled safely:

    * `3,` instead of `3`
    * `a-b` instead of `1-2`
    * Out-of-range values

* **Menu Command**

  * Type `menu` at any time
  * System asks for confirmation (yes/no)
  * On confirmation, safely returns to main menu

* **Rollback & Session Safety**

  * If user exits during creation or solving:

    * Puzzle is completely rolled back
    * No partial changes are saved
  * All puzzles are deleted automatically when session ends

* **Hidden Internal IDs**

  * Each puzzle has a unique internal ID
  * IDs are not shown to the user
  * IDs are non-human-readable

---

## 🧠 Architecture Overview

* Modular, class-based design
* One responsibility per class
* Clear separation between:

  * Puzzle state
  * Session management
  * Menu navigation
  * User input validation

Puzzle cloning is used to:

* Prevent accidental mutation
* Support rollback
* Enable safe solving and future solvers (BFS/DFS)

---

## ▶️ How to Run

```bash
python main.py
```

Follow the on-screen prompts to create or solve puzzles.

---

## 🛠️ Requirements

* Python **3.8 or higher**
* No external libraries required

---

## 📈 Future Extensions (Optional)

* Automatic solvers (BFS / DFS)
* Move count & optimal solution comparison
* Difficulty levels
* Persistent puzzle storage

---

Built for learning **DSA, clean design, and system thinking** — not just gameplay.

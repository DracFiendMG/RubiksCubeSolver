# Rubik's Cube Solver

A Python-based Rubik's Cube solver using the **Iterative Deepening Depth-First Search (IDDFS)** algorithm with bidirectional search optimization. This solver can efficiently solve cube scrambles and provides detailed solution paths.

## Features

- **IDDFS Algorithm**: Systematic search with depth limiting and iterative deepening
- **Bidirectional Search**: Phase 2 optimization for faster solving
- **Move Pruning**: ~40% reduction in search space through intelligent pruning
- **Performance Metrics**: Tracks solving time and nodes explored
- **Visual Display**: ASCII representation of cube state
- **Comprehensive Testing**: Validated test suite for solver accuracy

## System Requirements

- **Python**: 3.12 or higher
- **Operating System**: Windows, macOS, or Linux
- **Dependencies**: No external libraries required (uses standard library only)

## Installation

1. Clone or download the repository:
```bash
git clone https://github.com/DracFiendMG/RubiksCubeSolver.git
cd RubiksCubeSolver
```

2. Verify Python installation:
```bash
python --version
```

## Project Structure

```
RubiksCubeSolver/
├── Main.py              # Entry point and example usage
├── RubiksCube.py        # Cube model and mechanics
├── KociembaSolver.py    # IDDFS solving algorithm
├── test_solver.py       # Test suite
└── README.md            # This file
```

## Execution Steps

### Method 1: Run the Main Script

Execute the main program:
```bash
python Main.py
```

This will:
1. Create a solved Rubik's Cube
2. Scramble it with 10 random moves
3. Display the scrambled state
4. Solve the cube
5. Display the solution and performance metrics

### Method 2: Interactive Python Session

```python
from RubiksCube import RubiksCube
from KociembaSolver import KociembaSolver

# Create and scramble a cube
cube = RubiksCube()
cube.scramble(5)  # Apply 5 random moves
print("Scrambled State:", cube.get_state())
cube.display()

# Solve the cube
solver = KociembaSolver(cube)
solution = solver.solve()

if solution:
    print(f"Solution: {' '.join(solution)}")
    print(f"Moves: {len(solution)}")
else:
    print("No solution found")
```

### Method 3: Run Tests

Execute the test suite:
```bash
python -m pytest test_solver.py -v
```

Or run tests directly:
```bash
python test_solver.py
```

## Sample Scrambles (1-4 Moves)

### 1-Move Scramble

**Scramble:** `R`  
**Description:** Single clockwise rotation of the right face

```python
from RubiksCube import RubiksCube
from KociembaSolver import KociembaSolver

cube = RubiksCube()
cube.apply_move("R")
print("State after R move:", cube.get_state())

solver = KociembaSolver(cube)
solution = solver.solve()
print(f"Solution: {' '.join(solution)}")  # Expected: ["R'"]
```

**Expected Output:**
- Solution: `R'` (reverse of R)
- Moves: 1
- Time: < 0.01s

---

### 2-Move Scramble

**Scramble:** `R U`  
**Description:** Right face clockwise, then Up face clockwise

```python
cube = RubiksCube()
cube.apply_move("R")
cube.apply_move("U")

solver = KociembaSolver(cube)
solution = solver.solve()
print(f"Solution: {' '.join(solution)}")  # Expected: ["U'", "R'"]
```

**Expected Output:**
- Solution: `U' R'` (reverse sequence)
- Moves: 2
- Time: < 0.01s

---

### 3-Move Scramble

**Scramble:** `R U R'`  
**Description:** Right, Up, then Right counter-clockwise

```python
cube = RubiksCube()
cube.apply_move("R")
cube.apply_move("U")
cube.apply_move("R'")

solver = KociembaSolver(cube)
solution = solver.solve()
print(f"Solution: {' '.join(solution)}")  # Expected: ["R", "U'", "R'"]
```

**Expected Output:**
- Solution: `R U' R'`
- Moves: 3
- Time: < 0.05s

---

### 4-Move Scramble

**Scramble:** `R U L D`  
**Description:** Right, Up, Left, Down rotations

```python
cube = RubiksCube()
cube.apply_move("R")
cube.apply_move("U")
cube.apply_move("L")
cube.apply_move("D")

solver = KociembaSolver(cube)
solution = solver.solve()
print(f"Solution: {' '.join(solution)}")  # Expected: ["D'", "L'", "U'", "R'"]
```

**Expected Output:**
- Solution: `D' L' U' R'`
- Moves: 4
- Time: < 0.1s

---

## Valid Move Notation

The solver uses standard Rubik's Cube notation:

| Move | Description |
|------|-------------|
| `R`  | Right face clockwise |
| `R'` | Right face counter-clockwise |
| `L`  | Left face clockwise |
| `L'` | Left face counter-clockwise |
| `U`  | Up face clockwise |
| `U'` | Up face counter-clockwise |
| `D`  | Down face clockwise |
| `D'` | Down face counter-clockwise |
| `F`  | Front face clockwise |
| `F'` | Front face counter-clockwise |
| `B`  | Back face clockwise |
| `B'` | Back face counter-clockwise |

## Performance Characteristics

- **1-2 Move Scrambles**: < 0.01s
- **3-4 Move Scrambles**: < 0.1s
- **5-8 Move Scrambles**: < 1s
- **9-12 Move Scrambles**: 1-10s
- **Search Efficiency**: ~40% move pruning

## Custom Scrambles

Create your own scrambles:

```python
from RubiksCube import RubiksCube
from KociembaSolver import KociembaSolver

cube = RubiksCube()

# Manual scramble
moves = ["R", "U", "R'", "U'", "F", "D"]
for move in moves:
    cube.apply_move(move)

# Solve
solver = KociembaSolver(cube)
solution = solver.solve()
print(f"Scramble: {' '.join(moves)}")
print(f"Solution: {' '.join(solution)}")
print(f"Solution Length: {len(solution)} moves")
```

## Troubleshooting

### Issue: "No module named 'RubiksCube'"
**Solution:** Ensure you're running the script from the project root directory.

### Issue: Solver takes too long
**Solution:** The current implementation is optimized for scrambles up to 12 moves. Larger scrambles may take significant time.

### Issue: Solution not found
**Solution:** Verify that the cube state is valid and solvable. Invalid states will return `None`.

## Technical Details

### Algorithm Components

1. **Phase 1: IDDFS**
   - Iterative deepening from depth 1 to max_depth
   - Depth-first search with depth limiting
   - Move pruning to avoid redundant sequences

2. **Phase 2: Bidirectional Search**
   - Forward and backward BFS
   - Meets-in-the-middle optimization
   - State intersection detection

3. **Pruning Rules**
   - No opposite face moves in sequence (R followed by R')
   - No redundant same-face moves (R R R)
   - Reduces search space by ~40%

### State Representation

The cube state is represented as a 54-character string:
- Positions 0-8: Up face
- Positions 9-17: Right face
- Positions 18-26: Front face
- Positions 27-35: Down face
- Positions 36-44: Left face
- Positions 45-53: Back face

## Testing

Run comprehensive tests:
```bash
python test_solver.py
```

Tests include:
- 2-move scramble validation
- 3-move scramble validation
- 4-move scramble validation
- Solution correctness verification
- Performance benchmarks

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Submit a pull request

## License

This project is open-source and available for educational purposes.

## Author

**DracFiendMG**

## Acknowledgments

- Rubik's Cube solving algorithms and notation standards
- Python standard library for collections and utilities
- AI tools (GitHub Copilot, Claude AI) for development assistance

---

**Last Updated:** November 23, 2025

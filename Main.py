# Example usage
from KociembaSolver import KociembaSolver
from RubiksCube import RubiksCube


if __name__ == "__main__":
    # Create a cube and scramble it
    cube = RubiksCube()
    print("Initial solved cube: ")
    cube.display()
    scramble_moves = cube.scramble(10)
    print(f"Scramble: {' '.join(scramble_moves)}")
    cube.display()

    # Solve using Kociemba algorithm
    solver = KociembaSolver()
    solver.cube = cube

    solution = solver.solve()

    if solution:
        print(f"\nSuccessfully solved in {len(solution)} moves!")
    else:
        print("\nFailed to find solution!")
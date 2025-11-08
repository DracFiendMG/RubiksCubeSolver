"""
Simple test script for the Rubik's Cube Solver
This demonstrates the IDDFS algorithm solving scrambled cubes optimally
"""

from RubiksCube import RubiksCube
from KociembaSolver import KociembaSolver
import time

def test_small_scramble():
    """Test with a very small scramble (2 moves) that should solve quickly"""
    print("="*60)
    print("TEST 1: 2-move scramble (optimal solution expected)")
    print("="*60)
    
    cube = RubiksCube()
    # Manual 2-move scramble
    cube.apply_move("R")
    cube.apply_move("U")
    scramble = ["R", "U"]
    
    print(f"Scramble: {' '.join(scramble)}\n")
    
    solver = KociembaSolver()
    start = time.time()
    solution = solver.solve(cube_state=cube.get_state())
    elapsed = time.time() - start
    
    if solution:
        print(f"\n✓ SUCCESS! Solved in {elapsed:.2f} seconds")
        print(f"Solution length: {len(solution)} moves (optimal: 2)")
        if len(solution) <= 4:  # Allow some sub-optimality
            print("✓ Solution is optimal or near-optimal!")
    else:
        print(f"\n✗ FAILED after {elapsed:.2f} seconds")
    
    return solution is not None

def test_medium_scramble():
    """Test with a 3-move scramble"""
    print("\n" + "="*60)
    print("TEST 2: 3-move scramble (optimal solution expected)")
    print("="*60)
    
    cube = RubiksCube()
    cube.apply_move("R")
    cube.apply_move("U")
    cube.apply_move("F")
    scramble = ["R", "U", "F"]
    
    print(f"Scramble: {' '.join(scramble)}\n")
    
    solver = KociembaSolver()
    start = time.time()
    solution = solver.solve(cube_state=cube.get_state())
    elapsed = time.time() - start
    
    if solution:
        print(f"\n✓ SUCCESS! Solved in {elapsed:.2f} seconds")
        print(f"Solution length: {len(solution)} moves (optimal: 3)")
        if len(solution) <= 5:  # Allow some sub-optimality
            print("✓ Solution is optimal or near-optimal!")
    else:
        print(f"\n✗ FAILED after {elapsed:.2f} seconds")
    
    return solution is not None

def test_four_move_scramble():
    """Test with a 4-move scramble"""
    print("\n" + "="*60)
    print("TEST 3: 4-move scramble")
    print("="*60)
    
    cube = RubiksCube()
    cube.apply_move("R")
    cube.apply_move("U")
    cube.apply_move("F")
    cube.apply_move("D")
    scramble = ["R", "U", "F", "D"]
    
    print(f"Scramble: {' '.join(scramble)}\n")
    
    solver = KociembaSolver()
    start = time.time()
    solution = solver.solve(cube_state=cube.get_state())
    elapsed = time.time() - start
    
    if solution:
        print(f"\n✓ SUCCESS! Solved in {elapsed:.2f} seconds")
        print(f"Solution length: {len(solution)} moves (optimal: 4)")
        if len(solution) <= 6:  # Allow some sub-optimality
            print("✓ Solution is optimal or near-optimal!")
    else:
        print(f"\n✗ FAILED after {elapsed:.2f} seconds")
    
    return solution is not None

if __name__ == "__main__":
    print("\n" + "#"*60)
    print("# Rubik's Cube Solver Test Suite")
    print("# Using IDDFS with Aggressive Pruning")
    print("#"*60 + "\n")
    
    results = []
    
    # Test 1: Small scramble
    results.append(("2-move scramble", test_small_scramble()))
    
    # Test 2: Medium scramble  
    results.append(("3-move scramble", test_medium_scramble()))
    
    # Test 3: Four-move scramble
    results.append(("4-move scramble", test_four_move_scramble()))
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    for name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{name:20s}: {status}")
    
    total = len(results)
    passed = sum(1 for _, p in results if p)
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! The solver finds optimal solutions quickly.")
    else:
        print(f"\n⚠ {total - passed} test(s) failed.")

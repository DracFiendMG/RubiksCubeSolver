from RubiksCube import RubiksCube
from collections import deque

class KociembaSolver:
    def __init__(self):
        self.cube = RubiksCube()
        self.moves_phase1 = ['U', 'D', 'L', 'R', 'F', 'B', "U'", "D'", "L'", "R'", "F'", "B'", 'U2', 'D2', 'L2', 'R2',
                             'F2', 'B2']
        self.moves_phase2 = ['U', 'D', 'L2', 'R2', 'F2', 'B2', "U'", "D'"]

        # Precompute pruning tables (simplified for this implementation)
        self.pruning_tables = {}
    
    def _are_opposite_moves(self, move1, move2):
        """Check if two moves are opposites (cancel each other out)"""
        # Get base faces
        face1 = move1[0]
        face2 = move2[0]
        
        # Must be same face
        if face1 != face2:
            return False
        
        # Check if they're inverses
        # R and R' are opposites
        # R2 is NOT opposite to R or R' (different amounts)
        is_prime1 = move1.endswith("'")
        is_prime2 = move2.endswith("'")
        is_double1 = move1.endswith("2")
        is_double2 = move2.endswith("2")
        
        # R followed by R' (or vice versa) - opposites
        if (is_prime1 and not is_prime2 and not is_double2) or \
           (is_prime2 and not is_prime1 and not is_double1):
            return True
        
        return False

    def get_solved_state(self):
        """Get the string representation of solved cube"""
        solved = RubiksCube()
        return solved.get_state()

    def solve(self, cube_state=None):
        """Main solving function - uses IDDFS with aggressive pruning"""
        if cube_state:
            self.cube.set_state(cube_state)

        print("Initial cube state:")
        self.cube.display()

        # Save initial state
        initial_state_for_solving = self.cube.get_state()

        # Use iterative deepening DFS (memory efficient, finds shortest solution)
        print("\nSolving cube using iterative deepening search...")
        solution = self._iddfs_solve(max_depth=12)

        if not solution:
            print("Failed to find solution within depth limit!")
            return None

        print(f"\nSolution: {' '.join(solution)}")
        print(f"Total moves: {len(solution)}")

        # Verify solution
        self.cube.set_state(initial_state_for_solving)
        for move in solution:
            self.cube.apply_move(move)
        
        if self.cube.get_state() != self.get_solved_state():
            print("\n⚠ WARNING: Solution does not actually solve the cube!")
            self.cube.display()
            return None

        print("\nSolved cube:")
        self.cube.display()

        return solution
    
    def _iddfs_solve(self, max_depth=12):
        """Iterative Deepening DFS - finds shortest solution with minimal memory"""
        solved_state = self.get_solved_state()
        
        if self.cube.get_state() == solved_state:
            return []
        
        # Try increasing depths
        for depth in range(1, max_depth + 1):
            print(f"Trying depth {depth}...")
            result = self._dfs_limited(depth, [], solved_state)
            if result is not None:
                print(f"Solution found at depth {depth}!")
                return result
        
        return None
    
    def _dfs_limited(self, max_depth, path, goal_state):
        """DFS with depth limit and aggressive pruning"""
        # Goal check
        if self.cube.get_state() == goal_state:
            return path
        
        # Depth limit
        if len(path) >= max_depth:
            return None
        
        # Save state
        current_state = self.cube.get_state()
        
        # Try all moves
        all_moves = ['U', 'D', 'L', 'R', 'F', 'B', "U'", "D'", "L'", "R'", "F'", "B'", 
                     'U2', 'D2', 'L2', 'R2', 'F2', 'B2']
        
        for move in all_moves:
            # Aggressive pruning
            if not self._is_valid_next_move(path, move):
                continue
            
            # Apply move
            self.cube.apply_move(move)
            
            # Recurse
            result = self._dfs_limited(max_depth, path + [move], goal_state)
            if result is not None:
                return result
            
            # Backtrack
            self.cube.set_state(current_state)
        
        return None
    
    def _is_valid_next_move(self, path, next_move):
        """Check if next_move is a valid continuation of path (prunes redundant sequences)"""
        if not path:
            return True
        
        last_move = path[-1]
        last_face = last_move[0]
        next_face = next_move[0]
        
        # Rule 1: Don't apply same move twice in a row (e.g., R R -> use R2 instead)
        if last_move == next_move:
            return False
        
        # Rule 2: Don't apply opposite moves (e.g., R R' cancels out)
        if last_face == next_face and self._are_opposite_moves(last_move, next_move):
            return False
        
        # Rule 3: Don't apply more than 2 moves on the same face consecutively
        # (e.g., R R2 is redundant with R')
        if last_face == next_face:
            if len(path) >= 2 and path[-2][0] == next_face:
                return False
        
        return True
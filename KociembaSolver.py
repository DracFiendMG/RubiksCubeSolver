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
        self._init_pruning_tables()

    def _init_pruning_tables(self):
        """Initialize simplified pruning tables for the solver"""
        # In a full implementation, these would be large precomputed tables
        # For this example, we'll use a simplified approach
        pass

    def get_phase1_state(self):
        """Extract phase1 state: corner orientation, edge orientation, and E-slice edges"""
        state = self.cube.get_state()

        # Corner orientation (simplified)
        corners = [
            (state[8], state[9], state[20]),  # URF
            (state[6], state[18], state[38]),  # UFL
            (state[0], state[36], state[47]),  # ULB
            (state[2], state[45], state[29]),  # UBR
            (state[15], state[26], state[51]),  # DRF
            (state[17], state[44], state[33]),  # DLF
            (state[11], state[53], state[42]),  # DBL
            (state[9], state[35], state[24])  # DRB
        ]

        # Edge orientation (simplified)
        edges = [
            (state[5], state[10]),  # UR
            (state[7], state[19]),  # UF
            (state[3], state[37]),  # UL
            (state[1], state[28]),  # UB
            (state[23], state[50]),  # DR
            (state[25], state[16]),  # DF
            (state[21], state[41]),  # DL
            (state[27], state[32]),  # DB
            (state[12], state[46]),  # FR
            (state[14], state[39]),  # FL
            (state[30], state[48]),  # BL
            (state[32], state[52])  # BR
        ]

        # For this simplified implementation, we'll use a hash of the state
        return hash(state)

    def get_phase2_state(self):
        """Extract phase2 state: corner permutation, edge permutation, and E-slice edges"""
        # In a full implementation, this would compute specific coordinates
        # For this example, we'll use a simplified approach
        state = self.cube.get_state()
        return hash(state)

    def phase1_search(self, max_depth=12):
        """Phase 1: Solve to G1 group using iterative deepening DFS"""
        # Iterative deepening avoids the massive memory usage of BFS
        # and finds optimal solutions efficiently for small scrambles
        
        if self.is_phase1_solved():
            return []
        
        print("  Phase 1: Starting iterative deepening search...")
        
        # Try increasing depths until solution found
        for depth in range(1, max_depth + 1):
            print(f"  Phase 1: Trying depth {depth}...")
            result = self._phase1_dfs(depth, [])
            if result is not None:
                print(f"  Phase 1: Solution found at depth {depth}!")
                return result
        
        print(f"  Phase 1: No solution found within depth {max_depth}")
        return None
    
    def _phase1_dfs(self, max_depth, path):
        """DFS helper for phase1 with depth limit"""
        # Check goal
        if self.is_phase1_solved():
            return path
        
        # Check depth limit
        if len(path) >= max_depth:
            return None
        
        # Save current state
        current_state = self.cube.get_state()
        
        # Try each move
        for move in self.moves_phase1:
            # Prune redundant moves (don't undo the last move)
            if path and self._are_opposite_moves(path[-1], move):
                continue
            
            # Apply move
            self.cube.apply_move(move)
            
            # Recurse
            result = self._phase1_dfs(max_depth, path + [move])
            if result is not None:
                return result
            
            # Backtrack - restore state
            self.cube.set_state(current_state)
        
        return None

    def phase2_search(self, max_depth=16):
        """Phase 2: Solve completely from G1 group using bidirectional BFS (meet-in-middle)"""
        # Bidirectional search dramatically reduces search space: O(2*b^(d/2)) instead of O(b^d)
        # Increased max_depth to 16 since phase2 moves are restricted
        
        initial_state = self.cube.get_state()
        solved_state = self.get_solved_state()
        
        if initial_state == solved_state:
            return []
        
        print("  Phase 2: Starting bidirectional search (meet-in-the-middle)...")
        
        # Forward search from current state
        forward_visited = {initial_state: []}
        forward_queue = deque([initial_state])
        
        # Backward search from solved state
        backward_visited = {solved_state: []}
        backward_queue = deque([solved_state])
        
        max_half_depth = max_depth // 2 + 1
        
        for depth in range(max_half_depth):
            # Expand forward frontier one level
            if forward_queue:
                next_forward = deque()
                while forward_queue:
                    state = forward_queue.popleft()
                    path = forward_visited[state]
                    
                    if len(path) >= depth:
                        next_forward.append(state)
                        continue
                    
                    self.cube.set_state(state)
                    for move in self.moves_phase2:
                        # Prune: don't apply same move twice or opposite moves
                        if path and (path[-1] == move or self._are_opposite_moves(path[-1], move)):
                            continue
                        
                        self.cube.apply_move(move)
                        new_state = self.cube.get_state()
                        
                        # Check if we've met backward search
                        if new_state in backward_visited:
                            backward_path = backward_visited[new_state]
                            full_solution = path + [move] + self._reverse_path(backward_path)
                            print(f"  Phase 2: Solution found! (forward: {len(path)+1}, backward: {len(backward_path)}, total: {len(full_solution)} moves)")
                            return full_solution
                        
                        if new_state not in forward_visited:
                            forward_visited[new_state] = path + [move]
                            next_forward.append(new_state)
                        
                        # Undo
                        if move.endswith("'"):
                            self.cube.apply_move(move[0])
                        elif move.endswith("2"):
                            self.cube.apply_move(move)
                        else:
                            self.cube.apply_move(move + "'")
                
                forward_queue = next_forward
                if depth < 7 or depth % 2 == 0:
                    print(f"  Phase 2: Forward depth {depth + 1}, explored {len(forward_visited)} states, queue: {len(forward_queue)}")
            
            # Expand backward frontier one level
            if backward_queue:
                next_backward = deque()
                while backward_queue:
                    state = backward_queue.popleft()
                    path = backward_visited[state]
                    
                    if len(path) >= depth:
                        next_backward.append(state)
                        continue
                    
                    self.cube.set_state(state)
                    for move in self.moves_phase2:
                        # Prune: don't apply same move twice or opposite moves
                        if path and (path[-1] == move or self._are_opposite_moves(path[-1], move)):
                            continue
                        
                        self.cube.apply_move(move)
                        new_state = self.cube.get_state()
                        
                        # Check if we've met forward search
                        if new_state in forward_visited:
                            forward_path = forward_visited[new_state]
                            full_solution = forward_path + self._reverse_path(path + [move])
                            print(f"  Phase 2: Solution found! (forward: {len(forward_path)}, backward: {len(path)+1}, total: {len(full_solution)} moves)")
                            return full_solution
                        
                        if new_state not in backward_visited:
                            backward_visited[new_state] = path + [move]
                            next_backward.append(new_state)
                        
                        # Undo
                        if move.endswith("'"):
                            self.cube.apply_move(move[0])
                        elif move.endswith("2"):
                            self.cube.apply_move(move)
                        else:
                            self.cube.apply_move(move + "'")
                
                backward_queue = next_backward
                if depth < 7 or depth % 2 == 0:
                    print(f"  Phase 2: Backward depth {depth + 1}, explored {len(backward_visited)} states, queue: {len(backward_queue)}")
        
        print(f"  Phase 2: No solution found within depth {max_depth}")
        return None
    
    def _reverse_path(self, path):
        """Reverse a path and invert all moves"""
        reversed_moves = []
        for move in reversed(path):
            if move.endswith("'"):
                reversed_moves.append(move[0])  # U' -> U
            elif move.endswith("2"):
                reversed_moves.append(move)  # U2 -> U2 (self-inverse)
            else:
                reversed_moves.append(move + "'")  # U -> U'
        return reversed_moves
    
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

    def is_phase1_solved(self):
        """Check if phase1 goal is reached (cube in subgroup G1)"""
        # For a proper Kociemba phase1, we need:
        # 1. All edge pieces correctly oriented (U/D colors on U/D faces)
        # 2. All corner pieces correctly oriented
        # 3. E-slice edges in E-slice
        # 
        # Simplified but more robust check: all U/D colored stickers (W/Y) 
        # must be on U or D faces (orientation constraint)
        state = self.cube.get_state()
        
        # State format: U(0-8), R(9-17), F(18-26), D(27-35), L(36-44), B(45-53)
        # U and D face indices
        u_face_indices = set(range(0, 9))
        d_face_indices = set(range(27, 36))
        ud_indices = u_face_indices | d_face_indices
        
        # Check: all W and Y stickers must be on U or D faces
        for idx, sticker in enumerate(state):
            if sticker in ('W', 'Y') and idx not in ud_indices:
                return False
        
        # All U/D stickers properly oriented
        return True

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
    
    def _bidirectional_solve(self, max_depth=12):
        """Bidirectional BFS - searches from scrambled and solved states simultaneously"""
        initial_state = self.cube.get_state()
        solved_state = self.get_solved_state()
        
        if initial_state == solved_state:
            print("Cube is already solved!")
            return []
        
        # All moves for full solve
        all_moves = ['U', 'D', 'L', 'R', 'F', 'B', "U'", "D'", "L'", "R'", "F'", "B'", 
                     'U2', 'D2', 'L2', 'R2', 'F2', 'B2']
        
        # Forward from scrambled
        forward_visited = {initial_state: []}
        forward_frontier = [initial_state]
        
        # Backward from solved
        backward_visited = {solved_state: []}
        backward_frontier = [solved_state]
        
        max_half_depth = max_depth // 2 + 1
        
        for depth in range(max_half_depth):
            # Forward expansion - expand all states at current depth
            if forward_frontier:
                next_frontier = []
                for state in forward_frontier:
                    path = forward_visited[state]
                    self.cube.set_state(state)
                    
                    for move in all_moves:
                        # Enhanced pruning: avoid redundant move sequences
                        if not self._is_valid_next_move(path, move):
                            continue
                        
                        self.cube.apply_move(move)
                        new_state = self.cube.get_state()
                        
                        # Check if we've met backward search
                        if new_state in backward_visited:
                            backward_path = backward_visited[new_state]
                            full_solution = path + [move] + self._reverse_path(backward_path)
                            print(f"Solution found! (forward: {len(path)+1}, backward: {len(backward_path)}, total: {len(full_solution)} moves)")
                            return full_solution
                        
                        if new_state not in forward_visited:
                            forward_visited[new_state] = path + [move]
                            next_frontier.append(new_state)
                        
                        # Undo
                        if move.endswith("'"):
                            self.cube.apply_move(move[0])
                        elif move.endswith("2"):
                            self.cube.apply_move(move)
                        else:
                            self.cube.apply_move(move + "'")
                
                forward_frontier = next_frontier
                print(f"Forward depth {depth + 1}: {len(forward_visited)} states, frontier: {len(forward_frontier)}")
            
            # Backward expansion - expand all states at current depth
            if backward_frontier:
                next_frontier = []
                for state in backward_frontier:
                    path = backward_visited[state]
                    self.cube.set_state(state)
                    
                    for move in all_moves:
                        # Enhanced pruning: avoid redundant move sequences
                        if not self._is_valid_next_move(path, move):
                            continue
                        
                        self.cube.apply_move(move)
                        new_state = self.cube.get_state()
                        
                        # Check if we've met forward search
                        if new_state in forward_visited:
                            forward_path = forward_visited[new_state]
                            full_solution = forward_path + self._reverse_path(path + [move])
                            print(f"Solution found! (forward: {len(forward_path)}, backward: {len(path)+1}, total: {len(full_solution)} moves)")
                            return full_solution
                        
                        if new_state not in backward_visited:
                            backward_visited[new_state] = path + [move]
                            next_frontier.append(new_state)
                        
                        # Undo
                        if move.endswith("'"):
                            self.cube.apply_move(move[0])
                        elif move.endswith("2"):
                            self.cube.apply_move(move)
                        else:
                            self.cube.apply_move(move + "'")
                
                backward_frontier = next_frontier
                print(f"Backward depth {depth + 1}: {len(backward_visited)} states, frontier: {len(backward_frontier)}")
        
        print(f"No solution found within depth {max_depth}")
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
        
        # Rule 4: Maintain canonical ordering for opposite faces to avoid symmetries
        # For opposite face pairs (U/D, L/R, F/B), always apply in canonical order
        opposite_pairs = [('U', 'D'), ('D', 'U'), ('L', 'R'), ('R', 'L'), ('F', 'B'), ('B', 'F')]
        for face1, face2 in opposite_pairs:
            if last_face == face1 and next_face == face2:
                # Only allow this if last move wasn't just applied
                if len(path) >= 2 and path[-2][0] == next_face:
                    return False
        
        return True
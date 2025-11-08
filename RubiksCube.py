import random

class RubiksCube:
    def __init__(self):
        # Initialize solved cube state
        # Order: U, R, F, D, L, B
        self.faces = {
            'U': ['W'] * 9,  # White
            'R': ['R'] * 9,  # Red
            'F': ['G'] * 9,  # Green
            'D': ['Y'] * 9,  # Yellow
            'L': ['O'] * 9,  # Orange
            'B': ['B'] * 9  # Blue
        }

    def reset(self):
        """Reset cube to solved state"""
        self.faces = {
            'U': ['W'] * 9,
            'R': ['R'] * 9,
            'F': ['G'] * 9,
            'D': ['Y'] * 9,
            'L': ['O'] * 9,
            'B': ['B'] * 9
        }

    def get_state(self):
        """Get current cube state as a string"""
        state = ""
        for face in ['U', 'R', 'F', 'D', 'L', 'B']:
            state += ''.join(self.faces[face])
        return state

    def set_state(self, state):
        """Set cube state from string"""
        idx = 0
        for face in ['U', 'R', 'F', 'D', 'L', 'B']:
            self.faces[face] = list(state[idx:idx + 9])
            idx += 9

    def rotate_face(self, face, direction=1):
        """Rotate a face clockwise (direction=1) or counterclockwise (direction=-1)"""
        face_arr = self.faces[face]

        # Rotate the face itself
        if direction == 1:  # Clockwise
            new_face = [
                face_arr[6], face_arr[3], face_arr[0],
                face_arr[7], face_arr[4], face_arr[1],
                face_arr[8], face_arr[5], face_arr[2]
            ]
        else:  # Counterclockwise
            new_face = [
                face_arr[2], face_arr[5], face_arr[8],
                face_arr[1], face_arr[4], face_arr[7],
                face_arr[0], face_arr[3], face_arr[6]
            ]
        self.faces[face] = new_face

        # Rotate adjacent edges
        if face == 'U':
            if direction == 1:
                temp = self.faces['F'][0:3]
                self.faces['F'][0:3] = self.faces['R'][0:3]
                self.faces['R'][0:3] = self.faces['B'][0:3]
                self.faces['B'][0:3] = self.faces['L'][0:3]
                self.faces['L'][0:3] = temp
            else:
                temp = self.faces['F'][0:3]
                self.faces['F'][0:3] = self.faces['L'][0:3]
                self.faces['L'][0:3] = self.faces['B'][0:3]
                self.faces['B'][0:3] = self.faces['R'][0:3]
                self.faces['R'][0:3] = temp

        elif face == 'D':
            if direction == 1:
                temp = self.faces['F'][6:9]
                self.faces['F'][6:9] = self.faces['L'][6:9]
                self.faces['L'][6:9] = self.faces['B'][6:9]
                self.faces['B'][6:9] = self.faces['R'][6:9]
                self.faces['R'][6:9] = temp
            else:
                temp = self.faces['F'][6:9]
                self.faces['F'][6:9] = self.faces['R'][6:9]
                self.faces['R'][6:9] = self.faces['B'][6:9]
                self.faces['B'][6:9] = self.faces['L'][6:9]
                self.faces['L'][6:9] = temp

        elif face == 'F':
            if direction == 1:
                temp = [self.faces['U'][6], self.faces['U'][7], self.faces['U'][8]]
                self.faces['U'][6:9] = [self.faces['L'][8], self.faces['L'][5], self.faces['L'][2]]
                self.faces['L'][2], self.faces['L'][5], self.faces['L'][8] = self.faces['D'][0:3]
                self.faces['D'][0:3] = [self.faces['R'][6], self.faces['R'][3], self.faces['R'][0]]
                self.faces['R'][0], self.faces['R'][3], self.faces['R'][6] = temp[::-1]
            else:
                temp = [self.faces['U'][6], self.faces['U'][7], self.faces['U'][8]]
                self.faces['U'][6:9] = [self.faces['R'][0], self.faces['R'][3], self.faces['R'][6]][::-1]
                self.faces['R'][0], self.faces['R'][3], self.faces['R'][6] = self.faces['D'][2], self.faces['D'][1], \
                self.faces['D'][0]
                self.faces['D'][0:3] = [self.faces['L'][2], self.faces['L'][5], self.faces['L'][8]]
                self.faces['L'][2], self.faces['L'][5], self.faces['L'][8] = temp[::-1]

        elif face == 'B':
            if direction == 1:
                temp = self.faces['U'][0:3]
                self.faces['U'][0:3] = [self.faces['R'][2], self.faces['R'][5], self.faces['R'][8]]
                self.faces['R'][2], self.faces['R'][5], self.faces['R'][8] = self.faces['D'][8], self.faces['D'][7], \
                self.faces['D'][6]
                self.faces['D'][6:9] = [self.faces['L'][0], self.faces['L'][3], self.faces['L'][6]]
                self.faces['L'][0], self.faces['L'][3], self.faces['L'][6] = temp[::-1]
            else:
                temp = self.faces['U'][0:3]
                self.faces['U'][0:3] = [self.faces['L'][6], self.faces['L'][3], self.faces['L'][0]][::-1]
                self.faces['L'][0], self.faces['L'][3], self.faces['L'][6] = self.faces['D'][6:9]
                self.faces['D'][6:9] = [self.faces['R'][8], self.faces['R'][5], self.faces['R'][2]][::-1]
                self.faces['R'][2], self.faces['R'][5], self.faces['R'][8] = temp

        elif face == 'R':
            if direction == 1:
                temp = [self.faces['U'][2], self.faces['U'][5], self.faces['U'][8]]
                self.faces['U'][2], self.faces['U'][5], self.faces['U'][8] = [self.faces['F'][2], self.faces['F'][5],
                                                                              self.faces['F'][8]]
                self.faces['F'][2], self.faces['F'][5], self.faces['F'][8] = [self.faces['D'][2], self.faces['D'][5],
                                                                              self.faces['D'][8]]
                self.faces['D'][2], self.faces['D'][5], self.faces['D'][8] = [self.faces['B'][6], self.faces['B'][3],
                                                                              self.faces['B'][0]]
                self.faces['B'][0], self.faces['B'][3], self.faces['B'][6] = temp[::-1]
            else:
                temp = [self.faces['U'][2], self.faces['U'][5], self.faces['U'][8]]
                self.faces['U'][2], self.faces['U'][5], self.faces['U'][8] = [self.faces['B'][6], self.faces['B'][3],
                                                                              self.faces['B'][0]][::-1]
                self.faces['B'][0], self.faces['B'][3], self.faces['B'][6] = [self.faces['D'][8], self.faces['D'][5],
                                                                              self.faces['D'][2]]
                self.faces['D'][2], self.faces['D'][5], self.faces['D'][8] = [self.faces['F'][2], self.faces['F'][5],
                                                                              self.faces['F'][8]]
                self.faces['F'][2], self.faces['F'][5], self.faces['F'][8] = temp

        elif face == 'L':
            if direction == 1:
                temp = [self.faces['U'][0], self.faces['U'][3], self.faces['U'][6]]
                self.faces['U'][0], self.faces['U'][3], self.faces['U'][6] = [self.faces['B'][8], self.faces['B'][5],
                                                                              self.faces['B'][2]]
                self.faces['B'][2], self.faces['B'][5], self.faces['B'][8] = [self.faces['D'][6], self.faces['D'][3],
                                                                              self.faces['D'][0]]
                self.faces['D'][0], self.faces['D'][3], self.faces['D'][6] = [self.faces['F'][0], self.faces['F'][3],
                                                                              self.faces['F'][6]]
                self.faces['F'][0], self.faces['F'][3], self.faces['F'][6] = temp
            else:
                temp = [self.faces['U'][0], self.faces['U'][3], self.faces['U'][6]]
                self.faces['U'][0], self.faces['U'][3], self.faces['U'][6] = [self.faces['F'][0], self.faces['F'][3],
                                                                              self.faces['F'][6]]
                self.faces['F'][0], self.faces['F'][3], self.faces['F'][6] = [self.faces['D'][0], self.faces['D'][3],
                                                                              self.faces['D'][6]]
                self.faces['D'][0], self.faces['D'][3], self.faces['D'][6] = [self.faces['B'][8], self.faces['B'][5],
                                                                              self.faces['B'][2]][::-1]
                self.faces['B'][2], self.faces['B'][5], self.faces['B'][8] = temp[::-1]

    def apply_move(self, move):
        """Apply a move in standard notation (e.g., 'R', "R'", 'R2')"""
        if move.endswith("'"):
            self.rotate_face(move[0], -1)
        elif move.endswith("2"):
            self.rotate_face(move[0], 1)
            self.rotate_face(move[0], 1)
        else:
            self.rotate_face(move, 1)

    def scramble(self, moves=20):
        """Apply random moves to scramble the cube"""
        move_options = ['U', 'D', 'F', 'B', 'L', 'R', "U'", "D'", "F'", "B'", "L'", "R'", 'U2', 'D2', 'F2', 'B2', 'L2',
                        'R2']
        scramble_moves = []
        for _ in range(moves):
            move = random.choice(move_options)
            self.apply_move(move)
            scramble_moves.append(move)
        return scramble_moves

    def display(self):
        """Display the cube in a readable format"""
        u = self.faces['U']
        l = self.faces['L']
        f = self.faces['F']
        r = self.faces['R']
        b = self.faces['B']
        d = self.faces['D']

        print("      {} {} {}".format(u[0], u[1], u[2]))
        print("      {} {} {}".format(u[3], u[4], u[5]))
        print("      {} {} {}".format(u[6], u[7], u[8]))
        print()
        print("{} {} {}  {} {} {}  {} {} {}  {} {} {}".format(
            l[0], l[1], l[2], f[0], f[1], f[2], r[0], r[1], r[2], b[0], b[1], b[2]))
        print("{} {} {}  {} {} {}  {} {} {}  {} {} {}".format(
            l[3], l[4], l[5], f[3], f[4], f[5], r[3], r[4], r[5], b[3], b[4], b[5]))
        print("{} {} {}  {} {} {}  {} {} {}  {} {} {}".format(
            l[6], l[7], l[8], f[6], f[7], f[8], r[6], r[7], r[8], b[6], b[7], b[8]))
        print()
        print("      {} {} {}".format(d[0], d[1], d[2]))
        print("      {} {} {}".format(d[3], d[4], d[5]))
        print("      {} {} {}".format(d[6], d[7], d[8]))
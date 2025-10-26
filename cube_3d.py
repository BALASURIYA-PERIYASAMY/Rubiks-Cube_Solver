from PyQt5.QtWidgets import QOpenGLWidget
from OpenGL.GL import *
from OpenGL.GLU import *
from PyQt5.QtCore import QTimer
import math
import time

COLOR_MAP = {
    "W": (1,1,1),
    "Y": (1,1,0),
    "R": (1,0,0),
    "O": (1,0.5,0),
    "B": (0,0,1),
    "G": (0,1,0)
}

MOVE_AXIS = {
    "U": (0,1,0),
    "D": (0,-1,0),
    "F": (0,0,1),
    "B": (0,0,-1),
    "L": (-1,0,0),
    "R": (1,0,0)
}

class Cube3D(QOpenGLWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.angle = 0
        self.cube_faces = None  
        self.moves = []         
        self.current_move = 0

    def initializeGL(self):
        glClearColor(0,0,0,1)
        glEnable(GL_DEPTH_TEST)

    def resizeGL(self, w, h):
        glViewport(0,0,w,h)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45, w/h if h else 1, 0.1, 50.0)
        glMatrixMode(GL_MODELVIEW)

    def paintGL(self):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()
        glTranslatef(0,0,-10)
        glRotatef(self.angle, 1,1,0)

        if self.cube_faces:
            self.draw_colored_cube()
        else:
            self.draw_wire_cube()

    def draw_wire_cube(self):
        vertices = [
            [-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],
            [-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]
        ]
        edges = [
            (0,1),(1,2),(2,3),(3,0),
            (4,5),(5,6),(6,7),(7,4),
            (0,4),(1,5),(2,6),(3,7)
        ]
        glColor3f(0,1,0)
        glBegin(GL_LINES)
        for e in edges:
            for v in e:
                glVertex3fv(vertices[v])
        glEnd()

    def draw_colored_cube(self):
        # Draw cube with colored stickers using self.cube_faces
        size = 0.9
        faces = [
            ("U", [(-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1)]),
            ("D", [(-1,-1,-1),(-1,-1,1),(1,-1,1),(1,-1,-1)]),
            ("F", [(-1,-1,1),(-1,1,1),(1,1,1),(1,-1,1)]),
            ("B", [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1)]),
            ("L", [(-1,-1,-1),(-1,1,-1),(-1,1,1),(-1,-1,1)]),
            ("R", [(1,-1,-1),(1,-1,1),(1,1,1),(1,1,-1)])
        ]
        for f_idx, (face, verts) in enumerate(faces):
            glBegin(GL_QUADS)
            for i, v in enumerate(verts):
                color_char = self.cube_faces[face][i]  # 0-8 index for 3x3 grid (simplified)
                glColor3fv(COLOR_MAP.get(color_char, (1,1,1)))
                glVertex3fv(v)
            glEnd()

    def animate(self):
        self.angle += 1  
        self.update()
        self.animate_moves()

    def animate_moves(self):
        # TODO: Implement rotating a layer based on self.moves[self.current_move]
        pass

    def load_cube_faces(self, face_data):
        """
        face_data: dict {U,R,F,D,L,B} with 9-char strings
        """
        self.cube_faces = face_data
        self.update()

    def load_solution(self, moves):
        """
        moves: list of moves ['R','U','R\'','U\'']
        """
        self.moves = moves
        self.current_move = 0


    def animate_moves(self):
        """Animate cube solving moves step by step"""
        if not hasattr(self, "_animating"):
            self._animating = False
            self._current_step = 0
            self._step_angle = 0
            self._current_move_name = ""

        if self._animating:
            # Rotate small angle
            self._step_angle += 3  # degrees per frame
            if self._step_angle >= 90:
                self._step_angle = 0
                self._current_step += 1
                self._animating = False  # move complete
            self.update()
            return

        # Start next move
        if self.moves and self._current_step < len(self.moves):
            move = self.moves[self._current_step]
            self._current_move_name = move
            self._animating = True
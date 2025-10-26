# main.py

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QFileDialog, QVBoxLayout, QMessageBox
from PyQt5.QtCore import QTimer
from cube_solver import solve_cube
import color_detection as cd
from cube_3d import Cube3D

class CubeApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rubik's Cube Solver")
        self.setGeometry(400, 200, 600, 600)

        layout = QVBoxLayout()

        self.label = QLabel("Upload cube face images (U, R, F, D, L, B)")
        layout.addWidget(self.label)

        self.uploadBtn = QPushButton("Upload Images")
        self.uploadBtn.clicked.connect(self.upload_images)
        layout.addWidget(self.uploadBtn)

        self.solveBtn = QPushButton("Solve Cube")
        self.solveBtn.clicked.connect(self.solve_cube)
        self.solveBtn.setEnabled(False)
        layout.addWidget(self.solveBtn)

        # 3D cube widget
        self.cube = Cube3D(self)
        layout.addWidget(self.cube)

        # Timer for 3D animation
        self.timer = QTimer()
        self.timer.timeout.connect(self.cube.animate)
        self.timer.start(20)

        self.setLayout(layout)
        self.face_paths = {}

    def upload_images(self):
        faces = ["U", "R", "F", "D", "L", "B"]
        for face in faces:
            path, _ = QFileDialog.getOpenFileName(self, f"Select {face}.jpg")
            if path:
                self.face_paths[face] = path
        if len(self.face_paths) == 6:
            QMessageBox.information(self, "Success", "All faces uploaded!")
            self.solveBtn.setEnabled(True)

    def solve_cube(self):
        try:
            # Detect colors from each face image
            face_data = {}
            for face, path in self.face_paths.items():
                face_data[face] = cd.detect_face_colors(path)  # returns 9-char string

            # Solve cube using kociemba
            solution_str = solve_cube(face_data)
            QMessageBox.information(self, "Solution", solution_str)

            # Animate solution
            moves = solution_str.split()
            self.cube.load_solution(moves)
            self.cube.load_cube_faces(face_data)

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


def run_gui():
    app = QApplication(sys.argv)
    window = CubeApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    run_gui()

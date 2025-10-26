# gui.py
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QFileDialog, QVBoxLayout, QMessageBox
from PyQt5.QtCore import QTimer
from cube_3d import Cube3D
from main import start_solver
import color_detection as cd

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
        solution_str = start_solver(self.face_paths)
        QMessageBox.information(self, "Solution", solution_str)

        moves = solution_str.split()
        self.cube.load_solution(moves)
        face_data = {}
        for face, path in self.face_paths.items():
            face_data[face] = cd.detect_face_colors(path)
            self.cube.load_cube_faces(face_data)


def run_gui():
    app = QApplication(sys.argv)
    window = CubeApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    run_gui()

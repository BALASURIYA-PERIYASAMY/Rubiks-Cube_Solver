Rubik's Cube Solver (Python + PyQt5)

A Python-based application that solves a physical Rubik’s Cube by taking photos of its six faces, detecting the colors, and showing the solution with step-by-step 3D animation.

Table of Contents

Project Overview

Features

Technologies Used

Installation

Usage

Project Structure

How It Works

Future Improvements

Credits

Project Overview

This project allows users to:

Capture or upload images of all six faces of a Rubik’s Cube.

Automatically detect the colors of each sticker.

Compute the optimal solution using the Kociemba algorithm.

Visualize the solution in 3D with animation.

It is built using Python, PyQt5 for the GUI, OpenGL for 3D rendering, and OpenCV for image processing.

Features

Upload images for all six cube faces (Up, Down, Left, Right, Front, Back).

Automatic color detection of stickers.

Solve cube using the Kociemba two-phase algorithm.

Display the solution as a sequence of moves.

3D animated cube showing each move step-by-step.

Cross-platform: Works on Windows, Linux, and macOS.

Technologies Used

Python 3.13

PyQt5 — GUI development

OpenCV (cv2) — Image processing for color detection

PyOpenGL — 3D cube rendering and animation

kociemba — Cube solving algorithm

NumPy — Array manipulation and image processing

Installation

Clone the repository:

git clone https://github.com/your-username/RubikCubeSolver.git
cd RubikCubeSolver


Install Python dependencies:

py -m pip install PyQt5 PyOpenGL opencv-python numpy kociemba pillow


Make sure py or python points to Python 3.13 or higher.

Usage

Run the main application:

py main.py


Upload the six cube face images (U, R, F, D, L, B) using the GUI.

Click “Solve Cube”.

The app will:

Detect colors of each face

Compute the solution using kociemba

Show the solution in a popup

Animate the moves on the 3D cube

Project Structure
RubikCubeSolver/
│
├── main.py              # Entry point of the app (GUI + solver integration)
├── gui.py               # PyQt5 GUI logic and cube widget
├── cube_solver.py       # Solver using kociemba algorithm
├── cube_3d.py           # 3D cube rendering and animation
├── color_detection.py   # Detect colors from images using OpenCV
├── assets/              # Sample images or icons
├── README.md            # Project documentation
└── requirements.txt     # Optional: Python dependencies

How It Works

Color Detection:

OpenCV reads each uploaded image.

Each face is split into 9 squares.

Colors are mapped to standard Rubik’s colors: W, R, G, B, O, Y.

Cube Solving:

The six face color strings are concatenated into the order U R F D L B.

kociemba.solve() computes the minimal move solution (e.g., R U R' U').

3D Cube Animation:

Cube is rendered using PyOpenGL inside a PyQt5 widget.

Each solution move rotates the corresponding cube face in 3D.

Cube auto-rotates slowly when idle for better visualization.

Future Improvements

Real-time webcam capture of cube faces.

More accurate color calibration for different lighting conditions.

Step-by-step solution with Next/Previous buttons.

Double moves (R2, U2) fully animated.

Export solution as a video or GIF.

Credits

Kociemba algorithm: kociemba Python library

OpenCV: https://opencv.org

PyQt5: https://pypi.org/project/PyQt5/

PyOpenGL: https://pypi.org/project/PyOpenGL/

Author: Balasuriya
Date: 2025-10-26
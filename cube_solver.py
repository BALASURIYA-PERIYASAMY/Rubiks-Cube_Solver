# cube_solver.py
import kociemba

def solve_cube(face_data):
    """
    face_data: dict with keys U,R,F,D,L,B and values as 9-character strings of colors
    Example: face_data['U'] = "WWWWWWWWW"
    """
    # Concatenate faces in Kociemba order: U R F D L B
    cube_string = (
        face_data["U"] +
        face_data["R"] +
        face_data["F"] +
        face_data["D"] +
        face_data["L"] +
        face_data["B"]
    )
    try:
        solution = kociemba.solve(cube_string)
    except Exception as e:
        solution = f"Error solving cube: {e}"
    return solution

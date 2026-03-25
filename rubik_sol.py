import cv2
import numpy as np

# ---- SETTINGS ----
window_size = 480
grid_points = []
face_order = ['U', 'R', 'F', 'D', 'L', 'B']
center_samples = {}  # Stores BGR values for each face
scanned_faces = {}   # Stores final labels for each face
raw_faces = {}  # face → list of 9 BGRs

# ---- BUILD GRID POINTS (3x3) ----
def get_grid_points(size=480):
    step = size // 3
    points = []
    for y in range(3):
        for x in range(3):
            cx = x * step + step // 2
            cy = y * step + step // 2
            points.append((cx, cy))
    return points

# ---- MATCH COLOR TO NEAREST CENTER ----
def classify_by_nearest_center(sample_bgr, centers):
    def dist(c1, c2):
        return np.linalg.norm(np.array(c1) - np.array(c2))
    closest = min(centers.items(), key=lambda kv: dist(sample_bgr, kv[1]))
    return closest[0]  # Return face label like 'U', 'R', etc.

# ---- MAIN PROGRAM ----
cap = cv2.VideoCapture(0)
grid_points = get_grid_points(window_size)

for face in face_order:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.resize(frame, (window_size, window_size))

        # Draw grid
        for (x, y) in grid_points:
            cv2.rectangle(frame, (x - 20, y - 20), (x + 20, y + 20), (0, 255, 0), 2)

        cv2.putText(frame, f"Scan {face} face - press 'c' to capture, 'q' to quit",
                    (10, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

        cv2.imshow("Rubik's Cube Scanner", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):
            break
        elif key == ord('q'):
            cap.release()
            cv2.destroyAllWindows()
            exit()

    # Capture sticker BGR values
    current_face_bgrs = []
    for (x, y) in grid_points:
        roi = frame[y-10:y+10, x-10:x+10]
        avg_bgr = roi.mean(axis=0).mean(axis=0)
        current_face_bgrs.append(avg_bgr)

    raw_faces[face] = current_face_bgrs
    # Save center color as reference (sticker #4 is center)
    center_samples[face] = current_face_bgrs[4]

# Classify all 9 stickers based on nearest center
for face in face_order:
    bgr_list = raw_faces[face]
    face_labels = ''
    for bgr in bgr_list:
        face_labels += classify_by_nearest_center(bgr, center_samples)
    scanned_faces[face] = face_labels


cap.release()
cv2.destroyAllWindows()

# ---- BUILD FINAL CUBE STRING ----
cube_string = (
    scanned_faces['U'] +
    scanned_faces['R'] +
    scanned_faces['F'] +
    scanned_faces['D'] +
    scanned_faces['L'] +
    scanned_faces['B']
)

print("\n🧩 Final cube string:")
print(cube_string)

# Optional: Solve the cube
try:
    import kociemba
    solution = kociemba.solve(cube_string)
    print("\n🧠 Solution:")
    print(solution)
except ImportError:
    print("\n(You can now install kociemba and solve this cube string.)")
except Exception as e:
    print("Error solving cube:", e)

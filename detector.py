import cv2
import time
from picamera2 import Picamera2

# Initialize the camera
picam2 = Picamera2()

# Configure the camera
config = picam2.create_preview_configuration(main={"size": (640, 640), "format": "BGR888"})
picam2.configure(config)
picam2.start()

# Load the ArUco dictionary
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
aruco_params = cv2.aruco.DetectorParameters()

print("Starting ArUco marker detection. Press 'q' to quit.")

height = 1.5
dist_coeficient = (height * 1.534) / 640

while True:
    # Capture frame from the camera
    frame = picam2.capture_array()

    # Convert the frame to grayscale for ArUco detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect ArUco markers
    corners, ids, rejected = cv2.aruco.detectMarkers(gray, aruco_dict, parameters=aruco_params)

    # Draw detected markers and their IDs
    if ids is not None:
        cv2.aruco.drawDetectedMarkers(frame, corners, ids)
        for i in range(len(ids)):
            marker_id = ids[i][0]
            corner = corners[i][0]
            top_left = tuple(corner[0].astype(int))
            #print(top_left)
            aruco_centre = (sum([corner[i][0] for i in range(4)])/4, sum([corner[i][0] for i in range(4)])/4)
            centred_coords = (aruco_centre[0] - 320, -aruco_centre[1] + 320)
            #print(centred_coords)
            cv2.putText(frame, f"ID: {marker_id}", top_left, cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            delta_y = centred_coords[1] * dist_coeficient
            delta_x = centred_coords[0] * dist_coeficient
			
            print(delta_x, delta_y)

    # Display the frame
    cv2.imshow("ArUco Marker Detection", frame)

    # Check for user input to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Stopping video feed.")
        break

# Clean up
picam2.stop()
cv2.destroyAllWindows()

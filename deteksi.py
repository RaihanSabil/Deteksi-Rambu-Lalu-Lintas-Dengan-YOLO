import cv2
from ultralytics import YOLO

# Load your trained YOLO model
model = YOLO("bestrambu.pt")  # Replace with the correct path to your model file

# Initialize webcam
cap = cv2.VideoCapture(0)  # Use 0 for the default webcam

if not cap.isOpened():
    raise IOError("Cannot open webcam")

while True:
    # Capture frame-by-frame from the webcam
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # Perform object detection on the frame
    results = model(frame)

    # Annotate the frame with bounding boxes and labels
    annotated_frame = results[0].plot()  # Ensure this method is supported

    # Display the annotated frame
    cv2.imshow('YOLO Object Detection', annotated_frame)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Exiting...")
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
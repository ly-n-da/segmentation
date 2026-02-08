import cv2
import numpy as np

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Erreur : camera non détecte")
    exit()
while True:
    ret, frame = cap.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)
    _, mask = cv2.threshold(
        gray, 120, 255, cv2.THRESH_BINARY_INV
    )
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    circles = cv2.HoughCircles(
        gray,
        cv2.HOUGH_GRADIENT,
        dp=1.2,
        minDist=100,
        param1=50,
        param2=30,
        minRadius=20,
        maxRadius=60
    )

    bouchon_detecte = False

    if circles is not None:
        circles = np.uint16(np.around(circles))
        for x, y, r in circles[0]:
            bouchon_detecte = True
            cv2.circle(frame, (x, y), r, (0, 255, 0), 2)
            cv2.putText(
                frame, "BOUCHON OK",
                (x - 40, y - r - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (0, 255, 0), 2
            )
    if not bouchon_detecte:
        cv2.putText(
            frame, "BOUCHON MANQUANT (NOK)",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9, (0, 0, 255), 2
        )
    cv2.imshow("Flux Camera", frame)
    cv2.imshow("Masque de Segmentation", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

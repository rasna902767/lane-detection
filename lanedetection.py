import cv2
import numpy as np
import matplotlib.pyplot as plt

def canny(image):
    gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    blur = cv2.GaussianBlur(gray, (5,5), 0)
    canny = cv2.Canny(blur,50,150)
    return canny 

def ROI(image):
    height = image.shape[0]
    triangle = np.array([[
        (200, height),(1100, height),(550,250)]])
    mask = np.zeros_like(image)
    cv2.fillPoly( mask, triangle, 255)
    masked_image = cv2.bitwise_and(image,mask)
    return masked_image  

def display_line(image,lines):
    line_image = np.zeros_like(image)
    if lines is not None:
        for line in lines:
           x1,y1,x2,y2 = line.reshape(4)
           cv2.line(line_image,(x1,y1),(x2,y2),(255,255,0), 10)
    return line_image

def coordinates(image, line_parameters):
    if line_parameters is None:
        return None

    slope, intercept = line_parameters  # unpack m, c

    y1 = image.shape[0]           # bottom of the image
    y2 = int(y1 * 0.6)            # a bit above the bottom

    # x = (y - c) / m
    x1 = int((y1 - intercept) / slope)
    x2 = int((y2 - intercept) / slope)

    return np.array([x1, y1, x2, y2])


def average_slope(image, lines):
    if lines is None:
        return None

    left_fit = []
    right_fit = []

    for line in lines:
        x1, y1, x2, y2 = line.reshape(4)

        # NOTE: x first, then y
        slope, intercept = np.polyfit((x1, x2), (y1, y2), 1)

        if slope < 0:
            # left lane
            left_fit.append((slope, intercept))
        else:
            # right lane
            right_fit.append((slope, intercept))

    left_line = None
    right_line = None

    if left_fit:
        left_fit_avg = np.average(left_fit, axis=0)
        print("left_fit_avg:", left_fit_avg)
        left_line = coordinates(image, left_fit_avg)

    if right_fit:
        right_fit_avg = np.average(right_fit, axis=0)
        print("right_fit_avg:", right_fit_avg)
        right_line = coordinates(image, right_fit_avg)

    lines_out = []
    if left_line is not None:
        lines_out.append(left_line)
    if right_line is not None:
        lines_out.append(right_line)

    if not lines_out:
        return None

    return np.array(lines_out)

cap = cv2.VideoCapture("test2.mp4")
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    canny_image = canny(frame)
    cropped_image = ROI(canny_image)

    lines = cv2.HoughLinesP(
        cropped_image,
        2,
        np.pi/100,
        100,
        np.array([]),
        40,
        5
    )

    average_lines = average_slope(frame, lines)
    line_image = display_line(frame, average_lines)

    final_image = cv2.addWeighted(frame, 0.8, line_image, 1, 1)

    cv2.imshow("result", final_image)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

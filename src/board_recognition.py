import cv2
import pyautogui
from matplotlib.pyplot import gray
import numpy as np
import os

def detect_chessboard(image):
    pattern_size = (7, 7)  # Number of inner corners per chessboard row and column

    BOARD_SIZE = 800  # size we normalize to

    # Define maximum size for the board (adjustable)
    MAX_BOARD_SIZE = 490000  # Maximum area in pixels (example value)

    SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

    if image is None:
        raise ValueError("Image failed to load. Check the path.")

    # --- CONVERT TO GRAYSCALE ---
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # --- THRESHOLD TO FIND BOARD AREA ---
    _, thresh = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY)

    # --- FIND CONTOURS ---
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not contours:
        raise ValueError("No contours found.")
    
    valid_contours = []
    for cont in contours:
        x, y, w, h = cv2.boundingRect(cont)
        if x > (SCREEN_WIDTH/5)*3:
            valid_contours.append(cont)

    # --- GET LARGEST VALID CONTOUR (THE BOARD) ---
    largest = max(valid_contours, key=cv2.contourArea)
    x, y, w, h = cv2.boundingRect(largest)

    board = image[y:y+h, x:x+w]

    # --- RESIZE TO PERFECT SQUARE ---
    xratio = BOARD_SIZE / w
    yratio = BOARD_SIZE / h
    board = cv2.resize(board, (BOARD_SIZE, BOARD_SIZE))

    # --- SPLIT INTO 8x8 GRID ---
    square_size = BOARD_SIZE // 8
    squares = []
    square_cords = []

    for row in range(8):
        for col in range(8):
            x1 = int(col * square_size)
            y1 = int(row * square_size)
            x2 = int(x1 + square_size)
            y2 = int(y1 + square_size)

            square = board[y1:y2, x1:x2]
            squares.append(square)

            # Adjust coordinates to be relative to the original image with the ratios
            center_x = int((x1 + square_size // 2) / xratio + x)
            center_y = int((y1 + square_size // 2) / yratio + y)
            square_cords.append((center_x, center_y))

            # Debug: Draw the center of each square on the original image
            cv2.circle(image, (center_x, center_y), 5, (0, 255, 0), -1)

    # --- DEBUG VISUALIZATION ---
    debug = board.copy()

    # draw grid lines
    for i in range(9):
        cv2.line(debug, (0, int(i * square_size)), (BOARD_SIZE, int(i * square_size)), (0, 0, 255), 1)
        cv2.line(debug, (int(i * square_size), 0), (int(i * square_size), BOARD_SIZE), (0, 0, 255), 1)

    # --- SHOW RESULTS ---
    cv2.imshow("Detected Board", board)
    cv2.imshow("Grid", debug)
    cv2.imshow("Original Image with Centers", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    return squares, square_cords
    
if __name__ == "__main__":
    path = "src/recognition templates/chessboard.png"
    print(f"Checking if file exists at {path}: {os.path.exists(path)}")

    image = cv2.imread(path)
    squares, square_cords = detect_chessboard(image)

    targetletter = "a"
    targetnum = 1
    collumn = ord(targetletter) - ord("a")
    cv2.imshow("target square", squares[(8 - targetnum)*8+collumn])
    print(f"Screen coordinates of {targetletter}{targetnum}: {square_cords[(8 - targetnum)*8+collumn]}")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
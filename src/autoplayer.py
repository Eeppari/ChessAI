import chess
import chess.engine
import cv2
from chess_engine import get_best_move, make_move_on_screen, read_opponent_move
from board_recognition import detect_chessboard
import time, random as rand
from PIL import ImageGrab
import numpy as np


if __name__ == "__main__":
    engine = chess.engine.SimpleEngine.popen_uci("C:/stockfish/stockfish.exe")
    board = chess.Board()
    
    time.sleep(2)  # Give the user time to focus the chess window
    # Capture a screenshot of the entire screen
    screenshot = ImageGrab.grab()

    # Convert the screenshot to a NumPy array (compatible with OpenCV)
    image = np.array(screenshot)

    # Convert the image from RGB to BGR (OpenCV uses BGR format)
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    squares, square_cords = detect_chessboard(image)

    played_side = input("Select side ( White Black Both ): ").lower()
    if played_side in ["white", "black", "both"]:
        played_side = played_side.capitalize()
    else:
        played_side = "Both"

    turn = "White"
    game_ended = False
    while not game_ended:
        info = get_best_move(engine, board=board, analyse=True)
        if info["score"].is_mate():
            print(f"Mate in {info['score'].white().mate()} moves for White." if info["score"].white().mate() else f"Mate in {info['score'].black().mate()} moves for Black.")
        else:
            if info["score"].white().score() > 0:
                print(f"White is winning by {info['score'].white().score()}.")
            elif info["score"].black().score() > 0:
                print(f"Black is winning by {info['score'].black().score()}.")
            else:
                print("Position is tied.")
        if played_side == turn or played_side == "Both":
            best_move = get_best_move(engine, board=board)
            print(f"Best move for {turn} is {best_move}")
        while True:
            if played_side == turn or played_side == "Both":
                if best_move in board.legal_moves:
                    board.push(best_move)
                    time.sleep(rand.uniform(0.4, 1.4))  # Simulate thinking time
                    make_move_on_screen(square_cords, best_move)
                    break
                else:
                    print("Invalid move!")
            else:
                move = read_opponent_move(square_cords)
                if move is not None and chess.Move.from_uci(move) in board.legal_moves:
                    board.push(chess.Move.from_uci(move))
                    break
                else:
                    print("Invalid move!")
        turn = "White" if turn == "Black" else "Black"
        
        #Check board
        if board.is_checkmate() or board.is_stalemate() or board.is_insufficient_material():
            print("\nGame ended")
            print(f"Winner: {"White" if board.outcome().winner == True else "Tie" if board.outcome().winner == None else "Black"}")
            game_ended = True
        elif board.is_check():
            print(f"{turn} is in check!")
        print("-------")
    engine.quit()
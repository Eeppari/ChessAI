# chess_engine.py
import mouse
import time
import chess
import chess.engine
import random as rand

def get_best_move(engine, fen = None, board = None, analyse = False):
    board = board if fen == None else chess.Board(fen)
    if analyse == False:
        if rand.randrange(1000) < 5:  # 0.5% chance to make a random move
            result = rand.choice(list(board.legal_moves))
        result = engine.play(board, chess.engine.Limit(time=rand.uniform(0.2, 2.1))).move
    elif analyse == True:
        result = engine.analyse(board, chess.engine.Limit(time=0.2))
    return result

def make_move_on_screen(square_cords, move):
        original_position = mouse.get_position()
        from_square = move.uci()[:2]
        to_square = move.uci()[2:4]
    
        from_index = (8 - int(from_square[1])) * 8 + (ord(from_square[0]) - ord('a'))
        to_index = (8 - int(to_square[1])) * 8 + (ord(to_square[0]) - ord('a'))
    
        from_coords = square_cords[from_index]
        to_coords = square_cords[to_index]
    
        mouse.move(from_coords[0], from_coords[1], absolute=True, duration=0.1)
        mouse.click()
        time.sleep(0.1)
        mouse.move(to_coords[0], to_coords[1], absolute=True, duration=0.1)
        mouse.click()
        #time.sleep(0.1)
        #mouse.move(original_position[0], original_position[1], absolute=True, duration=0.1)

def read_opponent_move(square_cords):
    #The user clicks the screen in the squares where other player moved and moves
    #the program waits until the user clicks the screen and then returns the move that was made by the opponent
    mouse.wait(button="left", target_types=["down"])
    #Here we would need to check which square was clicked and return the move that was made
    from_click_position = mouse.get_position()
    mouse.wait(button="left", target_types=["up"])
    mouse.wait(button="left", target_types=["down"])
    to_click_position = mouse.get_position()

    # Determine which squares were clicked and return the corresponding move
    from_square = None
    to_square = None
    for i, coords in enumerate(square_cords):
        if abs(from_click_position[0] - coords[0]) < 20 and abs(from_click_position[1] - coords[1]) < 20:
            if i < 8:
                i = i + 56
            elif i > 55:
                i = i - 56
            else:
                if i//4//2 == 1:
                    i = i + 40
                elif i//4//2 == 2:
                    i = i + 24
                elif i//4//2 == 3:
                    i = i + 8
                elif i//4//2 == 4:
                    i = i - 8
                elif i//4//2 == 5:
                    i = i - 24
                elif i//4//2 == 6:
                    i = i - 40
            from_square = chess.SQUARE_NAMES[i]
        if abs(to_click_position[0] - coords[0]) < 20 and abs(to_click_position[1] - coords[1]) < 20:
            if i < 8:
                i = i + 56
            elif i > 55:
                i = i - 56
            else:
                if i//4//2 == 1:
                    i = i + 40
                elif i//4//2 == 2:
                    i = i + 24
                elif i//4//2 == 3:
                    i = i + 8
                elif i//4//2 == 4:
                    i = i - 8
                elif i//4//2 == 5:
                    i = i - 24
                elif i//4//2 == 6:
                    i = i - 40
            to_square = chess.SQUARE_NAMES[i]
    print(f"Clicked from {from_square} to {to_square}")
    if from_square and to_square:
        return from_square + to_square
    else:
        print("Invalid click positions, could not determine move.")
        return None

if __name__ == "__main__":
    fen = chess.STARTING_FEN
    best_move = get_best_move(fen)
    print(f"Best move: {best_move}")
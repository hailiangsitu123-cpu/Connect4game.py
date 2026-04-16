ROWS = 6
COLS = 7

def create_board():
    # Creates an empty board (6 rows x 7 columns)
    # Each cell is initialized with "."
    board = []
    for _ in range(ROWS):
        row = ["."]
        row *= COLS  # Repeat "." to fill the entire row
        board.append(row)  # Add the row to the board
    return board

def print_board(board):
    # Prints the board in a readable format
    print()
    for row in board:
        print(" ".join(row))  # Join elements with spaces
    print("1 2 3 4 5 6 7")  # Column labels for user input
    print()

def drop_piece(board, col, piece):
    # Drops a piece ("X" or "O") into the chosen column
    # Starts from the bottom row and goes upward
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == ".":  # If the spot is empty
            board[row][col] = piece  # Place the piece
            return True
    return False  # Column is full

def is_valid_column(board, col):
    # Checks if the chosen column is within bounds
    # and not already full (top cell must be empty)
    return 0 <= col < COLS and board[0][col] == "."

def check_winner(board, piece):
    # Checks if the given piece ("X" or "O") has 4 in a row

    # Horizontal check (left to right)
    for row in range(ROWS):
        for col in range(COLS - 3):
            if (board[row][col] == piece and
                board[row][col + 1] == piece and
                board[row][col + 2] == piece and
                board[row][col + 3] == piece):
                return True

    # Vertical check (top to bottom)
    for row in range(ROWS - 3):
        for col in range(COLS):
            if (board[row][col] == piece and
                board[row + 1][col] == piece and
                board[row + 2][col] == piece and
                board[row + 3][col] == piece):
                return True

    # Diagonal down-right check (\ direction)
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            if (board[row][col] == piece and
                board[row + 1][col + 1] == piece and
                board[row + 2][col + 2] == piece and
                board[row + 3][col + 3] == piece):
                return True

    # Diagonal up-right check (/ direction)
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            if (board[row][col] == piece and
                board[row - 1][col + 1] == piece and
                board[row - 2][col + 2] == piece and
                board[row - 3][col + 3] == piece):
                return True

    return False  # No winning condition found

def board_full(board):
    # Checks if the board is completely full (no "." in top row)
    for col in range(COLS):
        if board[0][col] == ".":
            return False
    return True

def main():
    # Main game loop
    board = create_board()
    current_player = "X"  # Start with player X

    while True:
        print_board(board)

        try:
            # Ask player for column (1-7), convert to 0-based index
            choice = int(input(f"Player {current_player}, choose a column (1-7): ")) - 1
        except ValueError:
            # Handle non-integer input
            print("Please enter a number from 1 to 7.")
            continue

        if not is_valid_column(board, choice):
            # If column is out of range or full
            print("That column is full or invalid. Try again.")
            continue

        # Place the piece
        drop_piece(board, choice, current_player)

        # Check if current player won
        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            break

        # Check for tie
        if board_full(board):
            print_board(board)
            print("It's a tie!")
            break

        # Switch players
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

# Start the game
main()

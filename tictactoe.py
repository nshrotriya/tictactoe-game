#!/usr/bin/env python3
"""
A simple Tic-Tac-Toe game for two players.
"""

def print_board(board):
    """Print the current state of the board."""
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print("\n")

def check_winner(board, player):
    """Check if the specified player has won."""
    # Check rows
    for i in range(0, 9, 3):
        if board[i] == board[i+1] == board[i+2] == player:
            return True
    
    # Check columns
    for i in range(3):
        if board[i] == board[i+3] == board[i+6] == player:
            return True
    
    # Check diagonals
    if board[0] == board[4] == board[8] == player:
        return True
    if board[2] == board[4] == board[6] == player:
        return True
    
    return False

def check_draw(board):
    """Check if the game is a draw."""
    return all(cell != ' ' for cell in board)

def get_valid_move(board):
    """Get a valid move from the current player."""
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] == ' ':
                return move
            else:
                print("Invalid move. Please choose an empty cell (1-9).")
        except ValueError:
            print("Please enter a number between 1 and 9.")

def play_game():
    """Main game loop."""
    print("Welcome to Tic-Tac-Toe!")
    print("Players take turns marking cells with X or O.")
    print("Cells are numbered 1-9, left to right, top to bottom.")
    print("\n")
    
    board = [' '] * 9
    current_player = 'X'
    
    while True:
        print_board(board)
        print(f"Player {current_player}'s turn.")
        
        move = get_valid_move(board)
        board[move] = current_player
        
        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins! Congratulations!")
            break
        
        if check_draw(board):
            print_board(board)
            print("It's a draw!")
            break
        
        # Switch player
        current_player = 'O' if current_player == 'X' else 'X'
    
    # Ask if players want to play again
    play_again = input("\nDo you want to play again? (y/n): ").lower()
    if play_again == 'y':
        play_game()
    else:
        print("Thanks for playing!")

if __name__ == "__main__":
    play_game()
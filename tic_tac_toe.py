import random
import os

class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

class Board:
    def __init__(self):
        self.grid = [[" " for _ in range(3)] for _ in range(3)]
    
    def display(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"\n{Colors.BOLD}{Colors.CYAN}╔════════════════════════════╗{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.CYAN}║     TIC-TAC-TOE GAME       ║{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.CYAN}╚════════════════════════════╝{Colors.ENDC}\n")
        
        for i in range(3):
            print(f"     ", end="")
            for j in range(3):
                cell = self.grid[i][j]
                if cell == "X":
                    print(f"{Colors.BOLD}{Colors.BLUE}{cell}{Colors.ENDC}", end="")
                elif cell == "O":
                    print(f"{Colors.BOLD}{Colors.RED}{cell}{Colors.ENDC}", end="")
                else:
                    print(f"{Colors.YELLOW} {Colors.ENDC}", end="")
                
                if j < 2:
                    print(f" {Colors.CYAN}│{Colors.ENDC} ", end="")
            print()
            if i < 2:
                print(f"     {Colors.CYAN}──┼───┼──{Colors.ENDC}")
        print()
    
    def is_valid_move(self, row, col):
        return 0 <= row < 3 and 0 <= col < 3 and self.grid[row][col] == " "
    
    def make_move(self, row, col, symbol):
        if self.is_valid_move(row, col):
            self.grid[row][col] = symbol
            return True
        return False
    
    def is_full(self):
        return all(cell != " " for row in self.grid for cell in row)
    
    def get_available_moves(self):
        moves = []
        for row in range(3):
            for col in range(3):
                if self.grid[row][col] == " ":
                    moves.append((row, col))
        return moves


class AI:
    def __init__(self, symbol, player_symbol):
        self.symbol = symbol
        self.player_symbol = player_symbol
    
    def check_winner(self, board, symbol):
        # Check rows
        for row in board.grid:
            if all(cell == symbol for cell in row):
                return True
        
        # Check columns
        for col in range(3):
            if all(board.grid[row][col] == symbol for row in range(3)):
                return True
        
        # Check diagonals
        if all(board.grid[i][i] == symbol for i in range(3)):
            return True
        if all(board.grid[i][2-i] == symbol for i in range(3)):
            return True
        
        return False
    
    def find_winning_move(self, board, symbol):
        for row, col in board.get_available_moves():
            board.grid[row][col] = symbol
            if self.check_winner(board, symbol):
                board.grid[row][col] = " "
                return (row, col)
            board.grid[row][col] = " "
        return None
    
    def get_move(self, board):
        # Win if possible
        move = self.find_winning_move(board, self.symbol)
        if move:
            board.make_move(move[0], move[1], self.symbol)
            return
        
        # Block player from winning
        move = self.find_winning_move(board, self.player_symbol)
        if move:
            board.make_move(move[0], move[1], self.symbol)
            return
        
        # Take center
        if board.is_valid_move(1, 1):
            board.make_move(1, 1, self.symbol)
            return
        
        # Take corner
        corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
        random.shuffle(corners)
        for row, col in corners:
            if board.is_valid_move(row, col):
                board.make_move(row, col, self.symbol)
                return
        
        # Take any available
        available = board.get_available_moves()
        if available:
            row, col = random.choice(available)
            board.make_move(row, col, self.symbol)


class Game:
    def __init__(self):
        self.board = Board()
        self.ai = AI("O", "X")
    
    def check_winner(self, symbol):
        # Check rows
        for row in self.board.grid:
            if all(cell == symbol for cell in row):
                return True
        
        # Check columns
        for col in range(3):
            if all(self.board.grid[row][col] == symbol for row in range(3)):
                return True
        
        # Check diagonals
        if all(self.board.grid[i][i] == symbol for i in range(3)):
            return True
        if all(self.board.grid[i][2-i] == symbol for i in range(3)):
            return True
        
        return False
    
    def player_move(self):
        while True:
            try:
                pos = int(input(f"\n{Colors.BOLD}{Colors.GREEN}Enter your move (1-9): {Colors.ENDC}"))
                if pos < 1 or pos > 9:
                    print(f"{Colors.RED}❌ Invalid! Enter 1-9.{Colors.ENDC}")
                    continue
                row, col = divmod(pos - 1, 3)
                if self.board.make_move(row, col, "X"):
                    return
                print(f"{Colors.RED}❌ Position taken!{Colors.ENDC}")
            except ValueError:
                print(f"{Colors.RED}❌ Enter a valid number.{Colors.ENDC}")
    
    def show_positions(self):
        print(f"\n{Colors.BOLD}{Colors.CYAN}Position Map:{Colors.ENDC}")
        print("  1 │ 2 │ 3")
        print("  ─────┼─────┼─────")
        print("  4 │ 5 │ 6")
        print("  ─────┼─────┼─────")
        print("  7 │ 8 │ 9\n")
    
    def start(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"\n{Colors.BOLD}{Colors.HEADER}")
        print("╔════════════════════════════════════╗")
        print("║   WELCOME TO TIC-TAC-TOE!          ║")
        print("╚════════════════════════════════════╝")
        print(f"{Colors.ENDC}")
        print(f"{Colors.BOLD}{Colors.BLUE}You are X{Colors.ENDC} vs {Colors.BOLD}{Colors.RED}AI is O{Colors.ENDC}\n")
        
        self.show_positions()
        input(f"{Colors.BOLD}{Colors.GREEN}Press Enter to start...{Colors.ENDC}")
        
        while True:
            self.board.display()
            
            # Player's turn
            self.player_move()
            
            if self.check_winner("X"):
                self.board.display()
                print(f"\n{Colors.BOLD}{Colors.GREEN}🎉 You win! 🎉{Colors.ENDC}\n")
                break
            
            if self.board.is_full():
                self.board.display()
                print(f"\n{Colors.BOLD}{Colors.YELLOW}🤝 It's a draw!{Colors.ENDC}\n")
                break
            
            # AI's turn
            print(f"{Colors.BOLD}{Colors.YELLOW}⏳ AI is thinking...{Colors.ENDC}")
            import time
            time.sleep(1)
            self.ai.get_move(self.board)
            
            if self.check_winner("O"):
                self.board.display()
                print(f"\n{Colors.BOLD}{Colors.RED}🤖 AI wins!{Colors.ENDC}\n")
                break
            
            if self.board.is_full():
                self.board.display()
                print(f"\n{Colors.BOLD}{Colors.YELLOW}🤝 It's a draw!{Colors.ENDC}\n")
                break


if __name__ == "__main__":
    game = Game()
    game.start()
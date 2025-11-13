import random
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Tuple

SudokuBoard = List[List[int]]
EMPTY_CELL = 0
DIFFICULTY_LEVELS = ["EASY", "INTERMEDIATE", "HARD", "EXPERT", "IMPOSSIBLE"]

DIFFICULTY_GIVENS = {
    "EASY": 40,
    "INTERMEDIATE": 32,
    "HARD": 27,
    "EXPERT": 23,
    "IMPOSSIBLE": 18
}

def find_empty(board: SudokuBoard) -> Tuple[int, int] | None:
    for r in range(9):
        for c in range(9):
            if board[r][c] == EMPTY_CELL:
                return (r, c)
    return None

def is_valid(board: SudokuBoard, num: int, pos: Tuple[int, int]) -> bool:
    row, col = pos

    if num in board[row]:
        return False


    if num in [board[r][col] for r in range(9)]:
        return False

    box_row_start = (row // 3) * 3
    box_col_start = (col // 3) * 3

    for r in range(box_row_start, box_row_start + 3):
        for c in range(box_col_start, box_col_start + 3):
            if board[r][c] == num:
                return False
    return True

def fill_board(board: SudokuBoard) -> bool:
    find = find_empty(board)
    if not find:
        return True

    row, col = find

    numbers = list(range(1, 10))
    random.shuffle(numbers)
    
    for num in numbers:
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            
            if fill_board(board):
                return True

        board[row][col] = EMPTY_CELL

    return False

def generate_full_board() -> SudokuBoard:
    board = [[EMPTY_CELL for _ in range(9)] for _ in range(9)]
    fill_board(board)
    return board

def count_solutions(board: SudokuBoard) -> int:
    temp_board = [row[:] for row in board]
    find = find_empty(temp_board)
    if not find:
        return 1

    row, col = find
    count = 0

    for num in range(1, 10):
        if is_valid(temp_board, num, (row, col)):
            temp_board[row][col] = num

            count += count_solutions(temp_board)
        
            temp_board[row][col] = EMPTY_CELL

            if count > 1:
                return count
    return count

def generate_sudoku_puzzle(difficulty_level: str) -> SudokuBoard:
    full_board = generate_full_board()
    puzzle = [row[:] for row in full_board]

    target_givens = DIFFICULTY_GIVENS.get(difficulty_level.upper(), 27)

    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    removed_count = 0

    for r, c in cells:
        current_givens = 81 - removed_count

        if current_givens <= target_givens:
            break

        temp_num = puzzle[r][c]
        puzzle[r][c] = EMPTY_CELL

        if count_solutions(puzzle) != 1:
            puzzle[r][c] = temp_num
        else:
            removed_count += 1
    return puzzle

class SudokuUI:
    def __init__(self, master: tk.Tk, initial_difficulty: str):
        self.master = master

        self.difficulty_var = tk.StringVar(master)
        self.difficulty_var.set(initial_difficulty.upper())

        self.main_frame = ttk.Frame(master, padding="20")
        self.main_frame.pack()

        self.start_new_game(initial_difficulty.upper())

    def start_new_game(self, difficulty: str):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        self.master.title(f"Python Sudoku Game - {difficulty}")

        self.initial_puzzle = generate_sudoku_puzzle(difficulty)
        self.current_board = [row[:] for row in self.initial_puzzle]
        self.user_entries = {}

        self.draw_controls(self.main_frame)
        self.draw_grid(self.main_frame)

        self.grid_frame.grid(row=1, column=0, pady=10) 


    def draw_grid(self, container: ttk.Frame):

        self.grid_frame = ttk.Frame(container, borderwidth=2, relief="solid")

        for r in range(9):
            for c in range(9):
                value = self.initial_puzzle[r][c]

                pady = (3, 0) if r % 3 == 0 and r != 0 else (0, 0)
                padx = (3, 0) if c % 3 == 0 and c != 0 else (0, 0)

                if value != 0:

                    cell = tk.Label(self.grid_frame, text=str(value), 
                                    font=('Arial', 16, 'bold'), width=2, height=1,
                                    bg='#E0E0E0', fg='#333333', relief='ridge')
                    cell.grid(row=r, column=c, sticky="nsew", padx=padx, pady=pady)
                
                else:
                    var = tk.StringVar()
                    var.trace_add("write", lambda name, index, mode, r=r, c=c, var=var: self.update_board(r, c, var))

                    cell = tk.Entry(self.grid_frame, textvariable=var, 
                                    font=('Arial', 16), width=2, justify='center', 
                                    validate='key', 
                                    validatecommand=(container.register(self.validate_input), '%P'),
                                    fg='blue')
                    cell.grid(row=r, column=c, sticky="nsew", padx=padx, pady=pady)
                    self.user_entries[(r, c)] = var


    def draw_controls(self, container: ttk.Frame):
        
        control_frame = ttk.Frame(container)
        control_frame.grid(row=0, column=0, pady=10, sticky='w')

        ttk.Label(control_frame, text="Dificuldade:").pack(side=tk.LEFT, padx=(0, 5))

        difficulty_menu = ttk.OptionMenu(
        control_frame, 
        self.difficulty_var, 
        self.difficulty_var.get(),
        *DIFFICULTY_LEVELS,
        command=self.start_new_game # Chama start_new_game com a nova dificuldade
        )
        difficulty_menu.pack(side=tk.LEFT, padx=(0, 20))

        check_button = ttk.Button(control_frame, text="Verificar", command=self.check_solution)
        check_button.pack(side=tk.LEFT, padx=10)

        solve_button = ttk.Button(control_frame, text="Resolver", command=self.solve_puzzle)
        solve_button.pack(side=tk.LEFT, padx=10)

    def validate_input(self, P: str) -> bool:
        if P == "" or (P.isdigit() and 1 <= int(P) <= 9 and len(P) <= 1):
            return True
        return False

    def update_board(self, r: int, c: int, var: tk.StringVar):
        value_str = var.get()
        value = int(value_str) if value_str.isdigit() else 0
        self.current_board[r][c] = value

    def check_solution(self):
        if find_empty(self.current_board):
            messagebox.showwarning("Atenção", "Preencha todas as células para verificar!")
            return

        check_board = [row[:] for row in self.current_board]

        if fill_board(check_board):
            messagebox.showinfo("Sucesso!", "Parabéns! O Sudoku está correto.")
        else:
            messagebox.showerror("Erro", "O tabuleiro preenchido está incorreto.")


    def solve_puzzle(self):
        solution_board = [row[:] for row in self.initial_puzzle]
        
        if fill_board(solution_board):
            for r in range(9):
                for c in range(9):
                    if (r, c) in self.user_entries:
                        self.user_entries[(r, c)].set(str(solution_board[r][c]))

            self.current_board = solution_board
            messagebox.showinfo("Resolvido", "O tabuleiro foi resolvido automaticamente.")
        else:
            messagebox.showerror("Erro", "Não foi possível encontrar uma solução para o puzzle.")

def main():
    root = tk.Tk()
    app = SudokuUI(root, initial_difficulty='INTERMEDIATE')

    root.mainloop()

if __name__ == "__main__":
    main()
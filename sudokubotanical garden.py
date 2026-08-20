# NEW SUDOKU

import tkinter as tk
import random

# ─── COLOURS ──────────────────────────────────────────────────────────────────
BG       = "#1B2A19"#main bg colour
CELL_A   = "#2A3D27"
CELL_B   = "#223020"
#for prefilled spaces
GIVEN_BG = "#263D23"
GIVEN_FG = "#A8D878"
#for input that we re entering
INPUT_FG = "#E8F8D0"
WRONG_FG = "#FF6B6B"
GOLD_FG  = "#FFD700"
BORDER_T = "#6AAB40"#for 3x3 grid lines
BORDER_N = "#3A5A28"#for normal grid lines
BTN_BG   = "#2E4A25"#button bg colour
#instead of writing colour everywhere in the code,we store them as variables
#hex colour code


# ─── SUDOKU LOGIC ─────────────────────────────────────────────────────────────

#rows numbered 0-8 in this code
#checks if placing the number is legal in the sudoku
def is_valid(board, row, col, num):
    #here num=number u re entering
    if num in board[row]: return False#gives entire row,if number already exists in the row again placing it is not allowed
    if num in [board[r][col] for r in range(9)]: return False#generates a list of all the elments in the column
    br, bc = (row // 3) * 3, (col // 3) * 3
    #floor division // divides the nos nd rounds the quotient down to nearest whole number
    #It finds the top-left corner of the 3×3 box
    
    #here we re iterating over the 3x3 grid
    #it chekcs all the 9 boxes for the number if no. found,then it reutrns false
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == num: return False
    return True#if all the above checks re passed,then it reutrns true


def solve(board):
    for r in range(9):
        for c in range(9):
            #find empty cell
            if board[r][c] == 0:
                for n in random.sample(range(1, 10), 9):
                    if is_valid(board, r, c, n):
                        board[r][c] = n
                        if solve(board): return True#if the number fits,try solving the rest of the board
                        #else undo move
                        board[r][c] = 0
                return False#no no.works
    return True#when no empty cells,completly solved


# ✅ EASY PUZZLE GENERATOR
def generate_puzzle(level="easy"):
    #creates an empty grid
    board = [[0]*9 for _ in range(9)]

    # Generate full solution
    solve(board)
    solution = [row[:] for row in board]

    # Difficulty levels
    if level == "easy":
        clues = random.randint(45, 50)
    elif level == "medium":
        clues = random.randint(36, 40)
    else:
        clues = random.randint(28, 32)

    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    removed = 81 - clues
    count = 0#counter that tracks how many cells have we removed so far

    for r, c in cells:
        if count >= removed:
            break
        #counts the number of non zero digits in the row nd column
        row_filled = sum(1 for x in board[r] if x != 0)
        col_filled = sum(1 for i in range(9) if board[i][c] != 0)

        # ensure puzzle stays easy
        #removes the digits
        if row_filled > 4 and col_filled > 4:
            board[r][c] = 0
            count += 1

    return board, solution


# ─── APP ──────────────────────────────────────────────────────────────────────

#converts logic to playable game window
#user defined class
class SudokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Botanical Sudoku")
        self.root.configure(bg=BG)
        self.root.state("zoomed")

        self.cells    = [[None]*9 for _ in range(9)]
        self.board    = []
        self.solution = []

        self._build_ui()
        self.root.update_idletasks()
        self._build_grid()
        self.new_game()

    def _build_ui(self):
        #creates a box/frame/container inside the window
        col = tk.Frame(self.root, bg=BG)
        col.place(relx=0.5, rely=0.5, anchor="center")
        #to place the sudoku in the middle of the page
        #relx=relative x

        tk.Label(col, text="Botanical Sudoku",
                 font=("Georgia", 34, "italic", "bold"),
                 bg=BG, fg="#C8E6A0").pack(pady=(0, 2))
        tk.Label(col, text="· Garden of Numbers ·",
                 font=("Georgia", 11, "italic"),
                 bg=BG, fg="#7DAB5A").pack(pady=(0, 14))
        #pady=to leave spaces/padding
        
        #used to cretae canvas
        self.grid_canvas = tk.Canvas(col, bg=BG, highlightthickness=0)
        self.grid_canvas.pack()
        
        #creating another frame inside col for buttons
        #bf=button frame
        bf = tk.Frame(col, bg=BG)
        bf.pack(pady=18)
        #tuple
        for txt, cmd, fg in [
            ("✓  Check",      self.check,     "#A8D878"),
            ("◈  Solve",      self.solve_all, "#D4A84B"),
            ("✦  New Garden", self.new_game,  "#7EC8A0"),
        ]:#tuple unpacking
            b = tk.Button(bf, text=txt, command=cmd,
                          font=("Arial", 11, "bold"),
                          bg=BTN_BG, fg=fg,
                          activebackground="#3D6130", activeforeground=fg,
                          relief="flat", padx=20, pady=9, cursor="hand2")#if cursor should be hand or arrow
            b.pack(side=tk.LEFT, padx=10)#places button horizontally
            b.bind("<Enter>", lambda e, btn=b: btn.config(bg="#3D6130"))
            b.bind("<Leave>", lambda e, btn=b: btn.config(bg=BTN_BG))

        self.msg = tk.Label(col, text="", font=("Georgia", 12, "italic"),
                            bg=BG, fg="#A8D878", height=2)
        self.msg.pack()

    def _build_grid(self):
        cell = min(54, (self.root.winfo_screenheight() - 320) // 9)
        thick, thin = 4, 1
        
        #calculates the pixel size nd draws lines accordingly
        def positions():
            pos, x = [], thick
            #x = current pixel position
            #pos is a list that stores all these positions
            for box in range(3):#3 3x3 boxes
                for i in range(3):#3 cells per box
                    pos.append(x)#current position where the cell starts
                    x += cell + (thin if i < 2 else thick)
            return pos
        #to create thick lines afetr 3 cells

        self.pos  = positions()
        total     = self.pos[-1] + cell + thick
        self.cell = cell
        
        #now grid is configured
        gc = self.grid_canvas
        gc.config(width=total, height=total)

        for r in range(9):
            for c in range(9):
                bg = CELL_A if (r//3 + c//3) % 2 == 0 else CELL_B
                gc.create_rectangle(self.pos[c], self.pos[r],
                                    self.pos[c]+cell, self.pos[r]+cell,
                                    fill=bg, outline="")
        #for big border around entire sudoku
        hw = thick / 2
        gc.create_rectangle(hw, hw, total-hw, total-hw,
                             outline=BORDER_T, width=thick)
        #drawing lines and giving then color
        for i in range(1, 9):
            color = BORDER_T if i % 3 == 0 else BORDER_N
            width = thick    if i % 3 == 0 else thin
            gc.create_line(self.pos[i], 0, self.pos[i], total, fill=color, width=width)
            gc.create_line(0, self.pos[i], total, self.pos[i], fill=color, width=width)
            
        #allows us to enter  digit
        #only 1 digit is allowed            
        vcmd = (self.root.register(
            lambda P: P == "" or (P.isdigit() and len(P) == 1 and P != "0")), "%P")
        
        #for creating entry widget
        for r in range(9):
            for c in range(9):
                bg = CELL_A if (r//3 + c//3) % 2 == 0 else CELL_B
                e  = tk.Entry(gc, width=1,
                              font=("Georgia", int(cell * 0.42), "bold"),
                              justify="center", relief="flat", bd=0,
                              bg=bg, fg=INPUT_FG, insertbackground=INPUT_FG,
                              highlightthickness=0,
                              validate="key", validatecommand=vcmd)
                gc.create_window(self.pos[c]+2, self.pos[r]+2, anchor="nw",
                                 width=cell-4, height=cell-4, window=e)
                self.cells[r][c] = e

    def new_game(self):
        self.msg.config(text="", fg="#A8D878")
        self.board, self.solution = generate_puzzle("easy")

        for r in range(9):
            for c in range(9):
                e  = self.cells[r][c]
                bg = CELL_A if (r//3 + c//3) % 2 == 0 else CELL_B
                #to reset each cell
                e.config(state="normal", fg=INPUT_FG, bg=bg,
                         disabledforeground=GIVEN_FG,
                         disabledbackground=GIVEN_BG)
                e.delete(0, tk.END)
                #to lock the prefilled nos
                if self.board[r][c] != 0:
                    e.insert(0, str(self.board[r][c]))
                    e.config(state="disabled")

    def check(self):
        ok = True
        for r in range(9):
            for c in range(9):
                e = self.cells[r][c]
                if e.cget("state") == "disabled":
                    continue
                val = e.get()
                if not val or int(val) != self.solution[r][c]:
                    ok = False
                    e.config(fg=WRONG_FG)
                else:
                    e.config(fg=INPUT_FG)

        if ok:
            self.msg.config(text="✦ Easy & correct! ✦", fg=GOLD_FG)
        else:
            self.msg.config(text="Some answers are incorrect", fg=WRONG_FG)

    def solve_all(self):
        for r in range(9):
            for c in range(9):
                e = self.cells[r][c]
                if e.cget("state") != "disabled":
                    e.delete(0, tk.END)
                    e.insert(0, str(self.solution[r][c]))
                    e.config(fg=GOLD_FG)

# ─── RUN ──────────────────────────────────────────────────────────────────────

root = tk.Tk()
SudokuApp(root)
root.mainloop()
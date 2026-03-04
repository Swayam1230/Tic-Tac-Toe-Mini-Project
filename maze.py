import tkinter as tk
import random
from collections import deque

CELL_SIZE = 20
ROWS, COLS = 21, 21  # Must be odd

WALL = 0
PATH = 1
START = 2
END = 3
SOLUTION = 4

class MazeApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Maze Generator & Solver")
        self.canvas = tk.Canvas(master, width=COLS*CELL_SIZE, height=ROWS*CELL_SIZE)
        self.canvas.pack()

        self.maze = [[WALL for _ in range(COLS)] for _ in range(ROWS)]

        btn_frame = tk.Frame(master)
        btn_frame.pack()
        tk.Button(btn_frame, text="Generate Maze", command=self.generate).pack(side=tk.LEFT, padx=10)
        tk.Button(btn_frame, text="Solve Maze", command=self.solve).pack(side=tk.LEFT, padx=10)

        self.generate()

    def generate(self):
        self.maze = [[WALL for _ in range(COLS)] for _ in range(ROWS)]

        def carve(x, y):
            directions = [(0, 2), (2, 0), (0, -2), (-2, 0)]
            random.shuffle(directions)
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 1 <= nx < ROWS - 1 and 1 <= ny < COLS - 1:
                    if self.maze[nx][ny] == WALL:
                        self.maze[x + dx // 2][y + dy // 2] = PATH
                        self.maze[nx][ny] = PATH
                        carve(nx, ny)

        self.maze[1][1] = PATH
        carve(1, 1)
        self.maze[1][1] = START
        self.maze[ROWS - 2][COLS - 2] = END
        self.draw_maze()

    def solve(self):
        start = (1, 1)
        end = (ROWS - 2, COLS - 2)
        queue = deque([start])
        parent = {}
        visited = set()
        visited.add(start)

        while queue:
            x, y = queue.popleft()
            if (x, y) == end:
                break
            for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                nx, ny = x + dx, y + dy
                if (0 <= nx < ROWS and 0 <= ny < COLS and 
                    self.maze[nx][ny] in [PATH, END] and (nx, ny) not in visited):
                    visited.add((nx, ny))
                    parent[(nx, ny)] = (x, y)
                    queue.append((nx, ny))

        # Reconstruct and mark solution path
        cell = end
        while cell != start:
            x, y = cell
            if self.maze[x][y] != END:
                self.maze[x][y] = SOLUTION
            cell = parent.get(cell)
            if cell is None:
                return
        self.draw_maze()

    def draw_maze(self):
        self.canvas.delete("all")
        for i in range(ROWS):
            for j in range(COLS):
                x1 = j * CELL_SIZE
                y1 = i * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                color = "black"
                if self.maze[i][j] == PATH:
                    color = "white"
                elif self.maze[i][j] == START:
                    color = "green"
                elif self.maze[i][j] == END:
                    color = "red"
                elif self.maze[i][j] == SOLUTION:
                    color = "blue"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

# Run app
if __name__ == "__main__":
    root = tk.Tk()
    app = MazeApp(root)
    root.mainloop()

import tkinter as tk
import random

class MazeSolver:
    def __init__(self, root):
        self.root = root
        self.root.title("Лабиринт")
        self.root.geometry("900x700")

        self.maze = []
        self.start_pos = None
        self.end_pos = None
        self.cell_size = 30
        self.solution_path = []

        self.animation_ids = []

        self.create_widgets()

    def create_widgets(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Button(frame, text="Сгенерировать лабиринт", command=self.generate_random_maze)\
            .pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Найти выход", command=self.solve_maze)\
            .pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Очистить решение", command=self.clear_solution)\
            .pack(side=tk.LEFT, padx=5)

        self.canvas = tk.Canvas(self.root, width=800, height=600, bg="white")
        self.canvas.pack()

    def generate_random_maze(self):
        self.clear_solution()

        rows = 21
        cols = 31
        self.maze = [[1 for _ in range(cols)] for _ in range(rows)]

        self.start_pos = (1, 1)
        self.end_pos = (rows - 2, cols - 2)

        self.carve_passages(1, 1)

        self.maze[self.start_pos[0]][self.start_pos[1]] = 0
        self.maze[self.end_pos[0]][self.end_pos[1]] = 0

        self.adjust_cell_size()
        self.draw_maze()

    def carve_passages(self, row, col):
        directions = [(0,2),(2,0),(0,-2),(-2,0)]
        random.shuffle(directions)

        for dr, dc in directions:
            r2 = row + dr
            c2 = col + dc
            if 1 <= r2 < len(self.maze)-1 and 1 <= c2 < len(self.maze[0])-1:
                if self.maze[r2][c2] == 1:
                    self.maze[row + dr//2][col + dc//2] = 0
                    self.maze[r2][c2] = 0
                    self.carve_passages(r2, c2)

    def adjust_cell_size(self):
        cols = len(self.maze[0])
        rows = len(self.maze)
        self.cell_size = min(750 // cols, 550 // rows, 40)

    def draw_maze(self):
        self.canvas.delete("all")
        rows = len(self.maze)
        cols = len(self.maze[0])

        maze_w = cols * self.cell_size
        maze_h = rows * self.cell_size
        self.offset_x = (800 - maze_w) // 2
        self.offset_y = (600 - maze_h) // 2

        for i in range(rows):
            for j in range(cols):
                x1 = self.offset_x + j * self.cell_size
                y1 = self.offset_y + i * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                color = "black" if self.maze[i][j] == 1 else "white"
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")

        self.draw_start_end()

    def draw_cell(self, row, col, color):
        x1 = self.offset_x + col * self.cell_size
        y1 = self.offset_y + row * self.cell_size
        self.canvas.create_rectangle(
            x1, y1, x1 + self.cell_size, y1 + self.cell_size,
            fill=color, outline="gray"
        )

    def draw_start_end(self):
        sx, sy = self.start_pos
        ex, ey = self.end_pos
        self.draw_cell(sx, sy, "green")
        self.draw_cell(ex, ey, "red")

    def solve_maze(self):
        if not self.maze:
            return

        self.clear_solution()

        self.solution_path = []
        if self.dfs(self.start_pos[0], self.start_pos[1], set()):
            self.solution_path.reverse()
            self.animate_solution()

    def dfs(self, row, col, visited):
        if (row < 0 or col < 0 or row >= len(self.maze) or col >= len(self.maze[0])):
            return False
        if self.maze[row][col] == 1 or (row, col) in visited:
            return False

        visited.add((row, col))

        if (row, col) == self.end_pos:
            self.solution_path = [(row, col)]
            return True

        for dr, dc in [(0,1),(1,0),(0,-1),(-1,0)]:
            if self.dfs(row+dr, col+dc, visited):
                self.solution_path.append((row, col))
                return True

        return False

    def animate_solution(self):
        for i, (r, c) in enumerate(self.solution_path):
            anim_id = self.root.after(
                i * 40,
                lambda rr=r, cc=c: self.animate_step(rr, cc)
            )
            self.animation_ids.append(anim_id)

    def animate_step(self, r, c):
        self.draw_cell(r, c, "#8b33c1")
        self.draw_start_end()

    def clear_solution(self):
        for anim in self.animation_ids:
            self.root.after_cancel(anim)
        self.animation_ids.clear()

        if self.maze:
            self.draw_maze()


def main():
    root = tk.Tk()
    app = MazeSolver(root)
    root.mainloop()

if __name__ == "__main__":
    main()

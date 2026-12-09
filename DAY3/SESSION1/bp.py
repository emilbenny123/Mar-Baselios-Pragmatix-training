class BikeandPath:
    n = 5

    def findPath(self, maze, row, col, path):
        # Boundary condition
        if row < 0 or col < 0 or row >= self.n or col >= self.n:
            return False
        # Check blocked or visited cell
        if maze[row][col] == 0:
            return False
        # Destination condition
        if row == 0 and col == 0:
            if all(d in path for d in "TLDR"):
                print("Path:", path)
                return True
            return False
        # Mark visited
        maze[row][col] = 0
        # Top
        if self.findPath(maze, row-1, col, path+"T"):
            maze[row][col] = 1
            return True
        # Left
        if self.findPath(maze, row, col-1, path+"L"):
            maze[row][col] = 1
            return True
        # Down
        if self.findPath(maze, row+1, col, path+"D"):
            maze[row][col] = 1
            return True
        # Right
        if self.findPath(maze, row, col+1, path+"R"):
            maze[row][col] = 1
            return True
        # Backtracking
        maze[row][col] = 1

        return False

maze = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 0, 1],
    [0, 0, 1, 1, 1],
    [1, 1, 1, 1, 1]
]
obj = BikeandPath()
print(obj.findPath(maze, 2, 2, ""))
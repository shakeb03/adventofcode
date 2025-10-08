def count_xmas(grid):
    word = "XMAS"
    rows, cols = len(grid), len(grid[0])
    directions = [
        (0, 1),   
        (0, -1),  
        (1, 0),   
        (-1, 0),  
        (1, 1),   
        (1, -1),  
        (-1, 1),  
        (-1, -1)  
    ]
    
    def in_bounds(r, c):
        return 0 <= r < rows and 0 <= c < cols

    def matches(r, c, dr, dc):
        for i in range(len(word)):
            nr, nc = r + dr * i, c + dc * i
            if not in_bounds(nr, nc) or grid[nr][nc] != word[i]:
                return False
        return True

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 'X': 
                for dr, dc in directions:
                    if matches(r, c, dr, dc):
                        count += 1
    return count


print("Enter the word search grid")

grid = []
while True:
    line = input().strip().upper()
    if not line:
        break
    grid.append(line)

if not grid:
    print("No input provided.")
else:
    print("\nNumber of XMAS occurrences:", count_xmas(grid))

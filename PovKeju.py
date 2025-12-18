import pygame
import random
import heapq
import time

pygame.init()

# Window Settings - DISESUAIKAN
WIDTH, HEIGHT = 1600, 900
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Algorithm Comparison - Mouse & Cheese")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
RED = (255, 100, 100)
GREEN = (100, 255, 100)
BLUE = (100, 150, 255)
YELLOW = (255, 200, 0)
PURPLE = (180, 100, 255)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)
LIGHT_BLUE = (220, 240, 255)
DARK_GRAY = (60, 60, 60)

# Maze Settings - SATU MAZE DULU, UKURAN YANG PAS
ROWS, COLS = 30, 30
CELL_SIZE = 16
MAZE_OFFSET_X = 50
MAZE_OFFSET_Y = 100

# Fonts
FONT_LARGE = pygame.font.Font(None, 44)
FONT_MEDIUM = pygame.font.Font(None, 28)
FONT_SMALL = pygame.font.Font(None, 22)
FONT_TINY = pygame.font.Font(None, 18)

class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.walls = {'top': True, 'right': True, 'bottom': True, 'left': True}
        self.visited = False
        
    def draw(self, win, offset_x, offset_y, highlight=None):
        x = self.col * CELL_SIZE + offset_x
        y = self.row * CELL_SIZE + offset_y
        
        pygame.draw.rect(win, WHITE, (x, y, CELL_SIZE, CELL_SIZE))
        
        if highlight:
            pygame.draw.rect(win, highlight, (x+2, y+2, CELL_SIZE-4, CELL_SIZE-4))
        
        wall_thickness = 2
        if self.walls['top']:
            pygame.draw.line(win, DARK_GRAY, (x, y), (x + CELL_SIZE, y), wall_thickness)
        if self.walls['right']:
            pygame.draw.line(win, DARK_GRAY, (x + CELL_SIZE, y), (x + CELL_SIZE, y + CELL_SIZE), wall_thickness)
        if self.walls['bottom']:
            pygame.draw.line(win, DARK_GRAY, (x, y + CELL_SIZE), (x + CELL_SIZE, y + CELL_SIZE), wall_thickness)
        if self.walls['left']:
            pygame.draw.line(win, DARK_GRAY, (x, y), (x, y + CELL_SIZE), wall_thickness)

def draw_mouse(win, x, y, size=7):
    """Draw a cute mouse"""
    pygame.draw.circle(win, (150, 150, 150), (x, y), size)
    pygame.draw.circle(win, (100, 100, 100), (x, y), size, 2)
    
    ear_offset = int(size * 0.6)
    ear_size = int(size * 0.5)
    pygame.draw.circle(win, PINK, (x - ear_offset, y - ear_offset), ear_size)
    pygame.draw.circle(win, PINK, (x + ear_offset, y - ear_offset), ear_size)
    
    eye_offset = int(size * 0.35)
    pygame.draw.circle(win, BLACK, (x - eye_offset, y - 2), 2)
    pygame.draw.circle(win, BLACK, (x + eye_offset, y - 2), 2)
    
    pygame.draw.circle(win, (255, 100, 150), (x, y + 2), 2)

def draw_cheese(win, x, y, size=7):
    """Draw cheese"""
    points = [
        (x - size, y + size//2),
        (x + size, y + size//2),
        (x, y - size)
    ]
    pygame.draw.polygon(win, YELLOW, points)
    pygame.draw.polygon(win, (200, 150, 0), points, 2)
    
    hole_size = max(2, size // 4)
    pygame.draw.circle(win, (220, 180, 0), (x - 2, y), hole_size)
    pygame.draw.circle(win, (220, 180, 0), (x + 2, y + 2), hole_size - 1)

class Button:
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
        
    def draw(self, win):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(win, color, self.rect, border_radius=8)
        pygame.draw.rect(win, BLACK, self.rect, 3, border_radius=8)
        
        text_surf = FONT_SMALL.render(self.text, True, WHITE if not self.is_hovered else BLACK)
        text_rect = text_surf.get_rect(center=self.rect.center)
        win.blit(text_surf, text_rect)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_hovered:
                return True
        return False

def generate_maze():
    maze = [[Cell(row, col) for col in range(COLS)] for row in range(ROWS)]
    stack = []
    current = maze[0][0]
    current.visited = True
    
    while True:
        neighbors = []
        row, col = current.row, current.col
        
        if row > 0 and not maze[row-1][col].visited:
            neighbors.append(('top', maze[row-1][col]))
        if col < COLS-1 and not maze[row][col+1].visited:
            neighbors.append(('right', maze[row][col+1]))
        if row < ROWS-1 and not maze[row+1][col].visited:
            neighbors.append(('bottom', maze[row+1][col]))
        if col > 0 and not maze[row][col-1].visited:
            neighbors.append(('left', maze[row][col-1]))
            
        if neighbors:
            direction, next_cell = random.choice(neighbors)
            
            if direction == 'top':
                current.walls['top'] = False
                next_cell.walls['bottom'] = False
            elif direction == 'right':
                current.walls['right'] = False
                next_cell.walls['left'] = False
            elif direction == 'bottom':
                current.walls['bottom'] = False
                next_cell.walls['top'] = False
            elif direction == 'left':
                current.walls['left'] = False
                next_cell.walls['right'] = False
                
            next_cell.visited = True
            stack.append(current)
            current = next_cell
        elif stack:
            current = stack.pop()
        else:
            break
    
    for row in maze:
        for cell in row:
            cell.visited = False
            
    return maze

def can_move(maze, row, col, direction):
    if not (0 <= row < ROWS and 0 <= col < COLS):
        return False
    cell = maze[row][col]
    
    if direction == 'up':
        return not cell.walls['top'] and row > 0
    elif direction == 'down':
        return not cell.walls['bottom'] and row < ROWS - 1
    elif direction == 'left':
        return not cell.walls['left'] and col > 0
    elif direction == 'right':
        return not cell.walls['right'] and col < COLS - 1
    return False

def get_neighbors(maze, pos):
    row, col = pos
    neighbors = []
    
    if can_move(maze, row, col, 'up'):
        neighbors.append((row - 1, col))
    if can_move(maze, row, col, 'down'):
        neighbors.append((row + 1, col))
    if can_move(maze, row, col, 'left'):
        neighbors.append((row, col - 1))
    if can_move(maze, row, col, 'right'):
        neighbors.append((row, col + 1))
    
    return neighbors

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def jps_real(maze, start, goal):
    """Real JPS Implementation dengan jumping"""
    start_time = time.time()
    
    def jump(current, direction, goal):
        """Jump function - skip unnecessary nodes"""
        row, col = current
        dr, dc = direction
        
        next_pos = (row + dr, col + dc)
        
        # Check bounds
        if not (0 <= next_pos[0] < ROWS and 0 <= next_pos[1] < COLS):
            return None
        
        # Check if we can move
        if dr == -1 and not can_move(maze, row, col, 'up'):
            return None
        elif dr == 1 and not can_move(maze, row, col, 'down'):
            return None
        elif dc == -1 and not can_move(maze, row, col, 'left'):
            return None
        elif dc == 1 and not can_move(maze, row, col, 'right'):
            return None
        
        # Found goal
        if next_pos == goal:
            return next_pos
        
        # Check for forced neighbors
        next_row, next_col = next_pos
        
        if dr != 0:  # Vertical movement
            # Check if we can move left/right from next but couldn't from current
            if can_move(maze, next_row, next_col, 'left') and not can_move(maze, row, col, 'left'):
                return next_pos
            if can_move(maze, next_row, next_col, 'right') and not can_move(maze, row, col, 'right'):
                return next_pos
        
        if dc != 0:  # Horizontal movement
            # Check if we can move up/down from next but couldn't from current
            if can_move(maze, next_row, next_col, 'up') and not can_move(maze, row, col, 'up'):
                return next_pos
            if can_move(maze, next_row, next_col, 'down') and not can_move(maze, row, col, 'down'):
                return next_pos
        
        # Continue jumping
        return jump(next_pos, direction, goal)
    
    def get_successors(current, goal, came_from):
        successors = []
        
        if current in came_from:
            parent = came_from[current]
            dr = current[0] - parent[0]
            dc = current[1] - parent[1]
            
            # Normalize
            if dr != 0:
                dr = dr // abs(dr)
            if dc != 0:
                dc = dc // abs(dc)
            
            # Prune: check direction we came from first
            if dr != 0:
                jp = jump(current, (dr, 0), goal)
                if jp:
                    successors.append(jp)
                
                # Check perpendicular
                if can_move(maze, current[0], current[1], 'left'):
                    jp = jump(current, (0, -1), goal)
                    if jp:
                        successors.append(jp)
                if can_move(maze, current[0], current[1], 'right'):
                    jp = jump(current, (0, 1), goal)
                    if jp:
                        successors.append(jp)
            elif dc != 0:
                jp = jump(current, (0, dc), goal)
                if jp:
                    successors.append(jp)
                
                if can_move(maze, current[0], current[1], 'up'):
                    jp = jump(current, (-1, 0), goal)
                    if jp:
                        successors.append(jp)
                if can_move(maze, current[0], current[1], 'down'):
                    jp = jump(current, (1, 0), goal)
                    if jp:
                        successors.append(jp)
        else:
            # Start node: try all directions
            for direction in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                dr, dc = direction
                can_go = False
                
                if dr == -1:
                    can_go = can_move(maze, current[0], current[1], 'up')
                elif dr == 1:
                    can_go = can_move(maze, current[0], current[1], 'down')
                elif dc == -1:
                    can_go = can_move(maze, current[0], current[1], 'left')
                elif dc == 1:
                    can_go = can_move(maze, current[0], current[1], 'right')
                
                if can_go:
                    jp = jump(current, direction, goal)
                    if jp:
                        successors.append(jp)
        
        return successors
    
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    explored = set()
    closed = set()
    
    while open_set:
        current = heapq.heappop(open_set)[1]
        
        if current in closed:
            continue
        
        closed.add(current)
        explored.add(current)
        
        if current == goal:
            # Reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            
            # Fill in jumped cells for visualization
            full_path = []
            for i in range(len(path) - 1):
                start_pos = path[i]
                end_pos = path[i + 1]
                
                full_path.append(start_pos)
                
                # Fill intermediate cells
                row, col = start_pos
                target_row, target_col = end_pos
                
                while (row, col) != (target_row, target_col):
                    if row < target_row:
                        row += 1
                    elif row > target_row:
                        row -= 1
                    if col < target_col:
                        col += 1
                    elif col > target_col:
                        col -= 1
                    
                    if (row, col) != (target_row, target_col):
                        full_path.append((row, col))
            
            full_path.append(goal)
            
            elapsed = time.time() - start_time
            return full_path, explored, elapsed
        
        # Get jump point successors
        successors = get_successors(current, goal, came_from)
        
        for successor in successors:
            if successor in closed:
                continue
            
            # Manhattan distance between jump points
            dist = abs(successor[0] - current[0]) + abs(successor[1] - current[1])
            tentative_g = g_score[current] + dist
            
            if successor not in g_score or tentative_g < g_score[successor]:
                came_from[successor] = current
                g_score[successor] = tentative_g
                f_score = tentative_g + heuristic(successor, goal)
                heapq.heappush(open_set, (f_score, successor))
    
    elapsed = time.time() - start_time
    return None, explored, elapsed

def draw_maze_with_paths(win, maze, offset_x, offset_y, all_results, current_algo=None):
    """Draw maze dengan semua path algorithms"""
    
    # Draw maze background
    maze_bg = pygame.Rect(offset_x-5, offset_y-5, COLS*CELL_SIZE+10, ROWS*CELL_SIZE+10)
    pygame.draw.rect(win, WHITE, maze_bg)
    pygame.draw.rect(win, BLACK, maze_bg, 3)
    
    # Draw maze cells
    for row in maze:
        for cell in row:
            cell.draw(win, offset_x, offset_y)
    
    # Draw all explored nodes (semi-transparent)
    for algo_name, data in all_results.items():
        if algo_name == current_algo or current_algo is None:
            color = data['color']
            explored = data['explored']
            path = data['path']
            
            if explored:
                for pos in explored:
                    if not path or pos not in path:
                        x = pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
                        y = pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
                        pygame.draw.circle(win, (*color[:3], 80), (x, y), 2)
    
    # Draw paths
    for algo_name, data in all_results.items():
        if algo_name == current_algo or current_algo is None:
            color = data['color']
            path = data['path']
            
            if path:
                for i in range(len(path) - 1):
                    pos = path[i]
                    next_pos = path[i + 1]
                    x1 = pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
                    y1 = pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
                    x2 = next_pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
                    y2 = next_pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
                    pygame.draw.line(win, color, (x1, y1), (x2, y2), 2)
    
    # Draw mouse at start
    start_x = 0 * CELL_SIZE + offset_x + CELL_SIZE // 2
    start_y = 0 * CELL_SIZE + offset_y + CELL_SIZE // 2
    draw_mouse(win, start_x, start_y, 7)
    
    # Draw cheese at goal
    goal_x = (COLS-1) * CELL_SIZE + offset_x + CELL_SIZE // 2
    goal_y = (ROWS-1) * CELL_SIZE + offset_y + CELL_SIZE // 2
    draw_cheese(win, goal_x, goal_y, 7)

def draw_stats_panel(win, x, y, width, height, all_results):
    """Draw statistics panel"""
    
    # Background
    pygame.draw.rect(win, WHITE, (x, y, width, height), border_radius=10)
    pygame.draw.rect(win, BLACK, (x, y, width, height), 3, border_radius=10)
    
    # Title
    title = FONT_MEDIUM.render("📊 Algorithm Statistics", True, BLACK)
    win.blit(title, (x + 15, y + 15))
    
    # Column headers
    col_y = y + 55
    headers = ["Algorithm", "Path", "Explored", "Time (ms)", "Optimal"]
    col_positions = [x + 15, x + 150, x + 230, x + 340, x + 460]
    
    for i, header in enumerate(headers):
        header_surf = FONT_SMALL.render(header, True, GRAY)
        win.blit(header_surf, (col_positions[i], col_y))
    
    # Draw line under headers
    pygame.draw.line(win, GRAY, (x + 15, col_y + 25), (x + width - 15, col_y + 25), 2)
    
    # Data rows
    row_y = col_y + 35
    for algo_name, data in all_results.items():
        color = data['color']
        
        # Algorithm name with color box
        pygame.draw.rect(win, color, (col_positions[0], row_y, 20, 20), border_radius=3)
        name_surf = FONT_SMALL.render(algo_name, True, BLACK)
        win.blit(name_surf, (col_positions[0] + 30, row_y + 2))
        
        # Path length
        path_text = str(data['path_length']) if data['path_length'] else "N/A"
        path_surf = FONT_SMALL.render(path_text, True, BLACK)
        win.blit(path_surf, (col_positions[1], row_y + 2))
        
        # Explored nodes
        explored_surf = FONT_SMALL.render(str(data['nodes_explored']), True, BLACK)
        win.blit(explored_surf, (col_positions[2], row_y + 2))
        
        # Time
        time_surf = FONT_SMALL.render(f"{data['time']*1000:.2f}", True, BLACK)
        win.blit(time_surf, (col_positions[3], row_y + 2))
        
        # Optimal
        optimal_text = "✓ YES" if data['is_optimal'] else "✗ NO"
        optimal_color = GREEN if data['is_optimal'] else RED
        optimal_surf = FONT_SMALL.render(optimal_text, True, optimal_color)
        win.blit(optimal_surf, (col_positions[4], row_y + 2))
        
        row_y += 35
    
    # Winner announcement
    winner_y = row_y + 15
    pygame.draw.line(win, GRAY, (x + 15, winner_y - 10), (x + width - 15, winner_y - 10), 2)
    
    # Find most efficient
    best_algo = max(all_results.items(), key=lambda x: x[1]['efficiency'])
    winner_text = f"🏆 Most Efficient: {best_algo[0]} ({best_algo[1]['efficiency']:.1f}%)"
    winner_surf = FONT_MEDIUM.render(winner_text, True, best_algo[1]['color'])
    win.blit(winner_surf, (x + 15, winner_y))

def main():
    clock = pygame.time.Clock()
    maze = generate_maze()
    start = (0, 0)
    goal = (ROWS-1, COLS-1)
    
    # Run JPS only first
    print("="*60)
    print("🐭 MAZE ALGORITHM COMPARISON 🧀")
    print("="*60)
    print("\nTesting JPS (Jump Point Search)...")
    jps_path, jps_explored, jps_time = jps_real(maze, start, goal)
    print(f"✓ JPS Complete: Path={len(jps_path) if jps_path else 'N/A'}, Explored={len(jps_explored)}, Time={jps_time*1000:.2f}ms")
    
    # Store results
    optimal_path_length = len(jps_path) if jps_path else None
    
    all_results = {
        "JPS": {
            "path": jps_path,
            "explored": jps_explored,
            "time": jps_time,
            "color": BLUE,
            "path_length": len(jps_path) if jps_path else None,
            "nodes_explored": len(jps_explored),
            "is_optimal": True,
            "efficiency": 100.0 if jps_path else 0
        }
    }
    
    # Buttons
    button_y = HEIGHT - 70
    btn_new_maze = Button(50, button_y, 180, 45, "🎲 New Maze", PURPLE, (220, 150, 255))
    btn_quit = Button(250, button_y, 180, 45, "🚪 Quit (ESC)", RED, (255, 150, 150))
    
    run = True
    while run:
        clock.tick(60)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                elif event.key == pygame.K_SPACE:
                    maze = generate_maze()
                    print("\n" + "="*60)
                    print("NEW MAZE GENERATED")
                    print("="*60)
                    
                    jps_path, jps_explored, jps_time = jps_real(maze, start, goal)
                    print(f"JPS: Path={len(jps_path) if jps_path else 'N/A'}, Explored={len(jps_explored)}, Time={jps_time*1000:.2f}ms")
                    
                    optimal_path_length = len(jps_path) if jps_path else None
                    
                    all_results["JPS"] = {
                        "path": jps_path,
                        "explored": jps_explored,
                        "time": jps_time,
                        "color": BLUE,
                        "path_length": len(jps_path) if jps_path else None,
                        "nodes_explored": len(jps_explored),
                        "is_optimal": True,
                        "efficiency": 100.0 if jps_path else 0
                    }
            
            if btn_new_maze.handle_event(event):
                maze = generate_maze()
                print("\n" + "="*60)
                print("NEW MAZE GENERATED")
                print("="*60)
                
                jps_path, jps_explored, jps_time = jps_real(maze, start, goal)
                print(f"JPS: Path={len(jps_path) if jps_path else 'N/A'}, Explored={len(jps_explored)}, Time={jps_time*1000:.2f}ms")
                
                optimal_path_length = len(jps_path) if jps_path else None
                
                all_results["JPS"] = {
                    "path": jps_path,
                    "explored": jps_explored,
                    "time": jps_time,
                    "color": BLUE,
                    "path_length": len(jps_path) if jps_path else None,
                    "nodes_explored": len(jps_explored),
                    "is_optimal": True,
                    "efficiency": 100.0 if jps_path else 0
                }
            
            if btn_quit.handle_event(event):
                run = False
        
        WIN.fill(LIGHT_BLUE)
        
        # Title
        title = FONT_LARGE.render("🐭 Maze Algorithm Test: JPS Only 🧀", True, BLACK)
        WIN.blit(title, (WIDTH//2 - title.get_width()//2, 20))
        
        # Instructions
        inst = FONT_SMALL.render("Press SPACE or click button for new maze | ESC to quit", True, BLACK)
        WIN.blit(inst, (WIDTH//2 - inst.get_width()//2, 65))
        
        # Draw maze (LEFT SIDE)
        maze_x = MAZE_OFFSET_X
        maze_y = MAZE_OFFSET_Y
        draw_maze_with_paths(WIN, maze, maze_x, maze_y, all_results)
        
        # Draw stats panel (RIGHT SIDE)
        stats_x = maze_x + COLS * CELL_SIZE + 50
        stats_y = maze_y
        stats_width = WIDTH - stats_x - 50
        stats_height = 300
        draw_stats_panel(WIN, stats_x, stats_y, stats_width, stats_height, all_results)
        
        # Info box below stats
        info_y = stats_y + stats_height + 30
        info_height = 200
        
        pygame.draw.rect(WIN, WHITE, (stats_x, info_y, stats_width, info_height), border_radius=10)
        pygame.draw.rect(WIN, BLACK, (stats_x, info_y, stats_width, info_height), 3, border_radius=10)
        
        info_title = FONT_MEDIUM.render("ℹ️ About JPS", True, BLACK)
        WIN.blit(info_title, (stats_x + 15, info_y + 15))
        
        info_texts = [
            "Jump Point Search (JPS) is an",
            "optimization of A* algorithm.",
            "",
            "Key Features:",
            "• Skips unnecessary nodes",
            "• Much fewer explored nodes",
            "• Still finds optimal path",
            "• Faster than standard A*"
        ]
        
        text_y = info_y + 50
        for text in info_texts:
            text_surf = FONT_SMALL.render(text, True, BLACK)
            WIN.blit(text_surf, (stats_x + 15, text_y))
            text_y += 22
        
        # Draw buttons
        btn_new_maze.draw(WIN)
        btn_quit.draw(WIN)
        
        pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    main()
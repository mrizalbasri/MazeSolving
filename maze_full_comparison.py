import pygame
import random
import heapq
import time

pygame.init()

# Window Settings
WIDTH, HEIGHT = 1100, 700
try:
    WIN = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
except:
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Algorithm Comparison - Global View")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (220, 220, 220)
RED = (255, 100, 100)
GREEN = (100, 255, 100)
BLUE = (100, 150, 255)
YELLOW = (255, 200, 0)
PURPLE = (180, 100, 255)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)
LIGHT_BLUE = (235, 245, 255)
DARK_GRAY = (60, 60, 60)

# Maze Settings
ROWS, COLS = 25, 25
CELL_SIZE = 12
MAZE_OFFSET_Y = 130

# Fonts
FONT_TITLE = pygame.font.Font(None, 40)
FONT_LARGE = pygame.font.Font(None, 32)
FONT_MEDIUM = pygame.font.Font(None, 26)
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
        pygame.draw.rect(win, BLACK, self.rect, 2, border_radius=8)
        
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


class AlgorithmRunner:
    def __init__(self, maze, start, goal, name):
        self.maze = maze
        self.start = start
        self.goal = goal
        self.name = name
        self.open_set = []
        self.came_from = {}
        self.g_score = {start: 0}
        self.f_score = {start: 0}
        self.explored = set([start])
        self.path = []
        self.finished = False
        self.start_time = 0
        self.elapsed_time = 0
        self.steps = 0
        self.initialized = False
        
        # Traversal animation state
        self.mouse_pos = start
        self.traversal_path_index = 0
        self.traversal_complete = False
    
    def initialize(self):
        self.start_time = time.time()
        self.initialized = True
        
    def step(self):
        pass

    def reconstruct_path(self, current):
        path = []
        while current in self.came_from:
            path.append(current)
            current = self.came_from[current]
        path.append(self.start)
        path.reverse()
        self.path = path

    def move_mouse_step(self):
        """Move mouse one step along path"""
        if self.finished and self.path and not self.traversal_complete:
            if self.traversal_path_index < len(self.path) - 1:
                self.traversal_path_index += 1
                self.mouse_pos = self.path[self.traversal_path_index]
            else:
                self.traversal_complete = True
        elif self.finished and not self.path:
            self.traversal_complete = True  # No path found

class AStarRunner(AlgorithmRunner):
    def initialize(self):
        super().initialize()
        heapq.heappush(self.open_set, (0, self.start))
        
    def step(self):
        if not self.open_set and not self.finished:
            self.finished = True
            self.elapsed_time = time.time() - self.start_time
            return

        if self.finished:
            return

        current = heapq.heappop(self.open_set)[1]
        
        if current == self.goal:
            self.reconstruct_path(current)
            self.finished = True
            self.elapsed_time = time.time() - self.start_time
            return
            
        self.explored.add(current)
        self.steps += 1
        
        for neighbor in get_neighbors(self.maze, current):
            tentative_g = self.g_score[current] + 1
            
            if neighbor not in self.g_score or tentative_g < self.g_score[neighbor]:
                self.came_from[neighbor] = current
                self.g_score[neighbor] = tentative_g
                f = tentative_g + heuristic(neighbor, self.goal)
                heapq.heappush(self.open_set, (f, neighbor))

class GreedyRunner(AlgorithmRunner):
    def initialize(self):
        super().initialize()
        heapq.heappush(self.open_set, (heuristic(self.start, self.goal), self.start))
        self.visited = {self.start}
        
    def step(self):
        if not self.open_set and not self.finished:
            self.finished = True
            self.elapsed_time = time.time() - self.start_time
            return

        if self.finished:
            return

        current = heapq.heappop(self.open_set)[1]
        self.explored.add(current)
        self.steps += 1
        
        if current == self.goal:
            self.reconstruct_path(current)
            self.finished = True
            self.elapsed_time = time.time() - self.start_time
            return
        
        for neighbor in get_neighbors(self.maze, current):
            if neighbor not in self.visited:
                self.visited.add(neighbor)
                self.came_from[neighbor] = current
                heapq.heappush(self.open_set, (heuristic(neighbor, self.goal), neighbor))

class JPSRunner(AlgorithmRunner):
    def initialize(self):
        super().initialize()
        heapq.heappush(self.open_set, (0, self.start))
        self.closed_set = set()
        
    def jump(self, pos, direction):
        row, col = pos
        dr, dc = direction
        next_row, next_col = row + dr, col + dc
        
        if not (0 <= next_row < ROWS and 0 <= next_col < COLS):
            return None
        
        if dr == -1 and not can_move(self.maze, row, col, 'up'): return None
        elif dr == 1 and not can_move(self.maze, row, col, 'down'): return None
        elif dc == -1 and not can_move(self.maze, row, col, 'left'): return None
        elif dc == 1 and not can_move(self.maze, row, col, 'right'): return None
        
        next_pos = (next_row, next_col)
        
        if next_pos == self.goal:
            return next_pos
        
        if dr != 0:
            if col > 0:
                if not can_move(self.maze, row, col, 'left') and can_move(self.maze, next_row, next_col, 'left'): return next_pos
            if col < COLS - 1:
                if not can_move(self.maze, row, col, 'right') and can_move(self.maze, next_row, next_col, 'right'): return next_pos
        
        if dc != 0:
            if row > 0:
                if not can_move(self.maze, row, col, 'up') and can_move(self.maze, next_row, next_col, 'up'): return next_pos
            if row < ROWS - 1:
                if not can_move(self.maze, row, col, 'down') and can_move(self.maze, next_row, next_col, 'down'): return next_pos
        
        if dr != 0:
            if can_move(self.maze, next_row, next_col, 'left') and self.jump(next_pos, (0, -1)) is not None: return next_pos
            if can_move(self.maze, next_row, next_col, 'right') and self.jump(next_pos, (0, 1)) is not None: return next_pos
        
        if dc != 0:
            if can_move(self.maze, next_row, next_col, 'up') and self.jump(next_pos, (-1, 0)) is not None: return next_pos
            if can_move(self.maze, next_row, next_col, 'down') and self.jump(next_pos, (1, 0)) is not None: return next_pos
            
        return self.jump(next_pos, direction)

    def get_successors(self, pos, parent):
        successors = []
        if parent is not None:
            dr = pos[0] - parent[0]
            dc = pos[1] - parent[1]
            dr = dr // abs(dr) if dr != 0 else 0
            dc = dc // abs(dc) if dc != 0 else 0
            
            if dr != 0:
                jp = self.jump(pos, (dr, 0))
                if jp: successors.append(jp)
                if can_move(self.maze, pos[0], pos[1], 'left'):
                    jp = self.jump(pos, (0, -1))
                    if jp: successors.append(jp)
                if can_move(self.maze, pos[0], pos[1], 'right'):
                    jp = self.jump(pos, (0, 1))
                    if jp: successors.append(jp)
            
            if dc != 0:
                jp = self.jump(pos, (0, dc))
                if jp: successors.append(jp)
                if can_move(self.maze, pos[0], pos[1], 'up'):
                    jp = self.jump(pos, (-1, 0))
                    if jp: successors.append(jp)
                if can_move(self.maze, pos[0], pos[1], 'down'):
                    jp = self.jump(pos, (1, 0))
                    if jp: successors.append(jp)
        else:
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                can_go = False
                if dr == -1: can_go = can_move(self.maze, pos[0], pos[1], 'up')
                elif dr == 1: can_go = can_move(self.maze, pos[0], pos[1], 'down')
                elif dc == -1: can_go = can_move(self.maze, pos[0], pos[1], 'left')
                elif dc == 1: can_go = can_move(self.maze, pos[0], pos[1], 'right')
                
                if can_go:
                    jp = self.jump(pos, (dr, dc))
                    if jp: successors.append(jp)
        return successors

    def step(self):
        if not self.open_set and not self.finished:
            self.finished = True
            self.elapsed_time = time.time() - self.start_time
            return

        if self.finished:
            return

        current = heapq.heappop(self.open_set)[1]
        
        if current in self.closed_set:
            return
            
        self.closed_set.add(current)
        self.explored.add(current)
        self.steps += 1
        
        if current == self.goal:
            # JPS Path interpolation for display
            path = []
            temp = current
            while temp in self.came_from:
                path.append(temp)
                temp = self.came_from[temp]
            path.append(self.start)
            path.reverse()
            
            full_path = []
            for i in range(len(path) - 1):
                curr_pos = path[i]
                next_pos = path[i + 1]
                full_path.append(curr_pos)
                r, c = curr_pos
                target_r, target_c = next_pos
                
                # Simple line interpolation
                while (r, c) != (target_r, target_c):
                    if r < target_r: r += 1
                    elif r > target_r: r -= 1
                    if c < target_c: c += 1
                    elif c > target_c: c -= 1
                    if (r, c) != (target_r, target_c):
                        full_path.append((r, c))
            full_path.append(self.goal)
            self.path = full_path
            
            self.finished = True
            self.elapsed_time = time.time() - self.start_time
            return
        
        parent = self.came_from.get(current, None)
        successors = self.get_successors(current, parent)
        
        for successor in successors:
            if successor in self.closed_set:
                continue
            
            dist = abs(successor[0] - current[0]) + abs(successor[1] - current[1])
            tentative_g = self.g_score[current] + dist
            
            if successor not in self.g_score or tentative_g < self.g_score[successor]:
                self.came_from[successor] = current
                self.g_score[successor] = tentative_g
                f = tentative_g + heuristic(successor, self.goal)
                heapq.heappush(self.open_set, (f, successor))



def draw_single_maze(win, maze, offset_x, offset_y, explored, path, title, color, stats, mouse_pos=None):
    """Draw single maze dengan path dan explored nodes"""
    
    # Background
    maze_bg = pygame.Rect(offset_x-5, offset_y-5, COLS*CELL_SIZE+10, ROWS*CELL_SIZE+10)
    pygame.draw.rect(win, WHITE, maze_bg)
    pygame.draw.rect(win, BLACK, maze_bg, 3, border_radius=5)
    
    # Draw cells
    for row in maze:
        for cell in row:
            cell.draw(win, offset_x, offset_y)
    
    # Draw explored nodes
    if explored:
        for pos in explored:
            if not path or pos not in path:
                x = pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
                y = pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
                
                if "JPS" in title:
                    pygame.draw.circle(win, color, (x, y), 4)
                    pygame.draw.circle(win, BLACK, (x, y), 4, 1)
                else:
                    pygame.draw.circle(win, (*color[:3], 80), (x, y), 2)
    
    # Draw path
    if path:
        points = []
        for pos in path:
            x = pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
            y = pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
            points.append((x, y))
        
        if len(points) > 1:
            pygame.draw.lines(win, color, False, points, 3)
    
    # Mouse and cheese
    if mouse_pos:
        r, c = mouse_pos
        mouse_screen_x = c * CELL_SIZE + offset_x + CELL_SIZE // 2
        mouse_screen_y = r * CELL_SIZE + offset_y + CELL_SIZE // 2
        draw_mouse(win, mouse_screen_x, mouse_screen_y, 7)
    else:
        # Default start
        start_x = 0 * CELL_SIZE + offset_x + CELL_SIZE // 2
        start_y = 0 * CELL_SIZE + offset_y + CELL_SIZE // 2
        draw_mouse(win, start_x, start_y, 7)
    
    goal_x = (COLS-1) * CELL_SIZE + offset_x + CELL_SIZE // 2
    goal_y = (ROWS-1) * CELL_SIZE + offset_y + CELL_SIZE // 2
    draw_cheese(win, goal_x, goal_y, 7)
    
    # Title
    title_surf = FONT_MEDIUM.render(title, True, WHITE)
    title_bg = pygame.Rect(offset_x, offset_y - 40, COLS*CELL_SIZE, 32)
    pygame.draw.rect(win, color, title_bg, border_radius=5)
    title_rect = title_surf.get_rect(center=title_bg.center)
    win.blit(title_surf, title_rect)
    
    # Stats below maze
    if stats:
        y_offset = offset_y + ROWS * CELL_SIZE + 15
        for stat in stats:
            stat_surf = FONT_SMALL.render(stat, True, BLACK)
            win.blit(stat_surf, (offset_x + 8, y_offset))
            y_offset += 24

def draw_comparison_table(win, results, optimal_path):
    """Draw comparison table at bottom"""
    w, h = win.get_size()
    
    table_x = 60
    table_y = h - 220
    
    # Title
    title = FONT_LARGE.render("COMPARISON RESULTS", True, BLACK)
    win.blit(title, (table_x, table_y - 45))
    
    # Headers
    headers = ["Algorithm", "Path Length", "Nodes Explored", "Time (ms)", "Optimal", "Efficiency"]
    col_widths = [200, 130, 160, 120, 110, 130]
    
    x_pos = table_x
    for i, header in enumerate(headers):
        pygame.draw.rect(win, GRAY, (x_pos, table_y, col_widths[i], 32), border_radius=5)
        pygame.draw.rect(win, BLACK, (x_pos, table_y, col_widths[i], 32), 2, border_radius=5)
        
        header_surf = FONT_SMALL.render(header, True, WHITE)
        header_rect = header_surf.get_rect(center=(x_pos + col_widths[i]//2, table_y + 16))
        win.blit(header_surf, header_rect)
        x_pos += col_widths[i] + 8
    
    # Data rows
    y_pos = table_y + 40
    for algo_name, data in results.items():
        x_pos = table_x
        color = data['color']
        
        # Algorithm name
        pygame.draw.rect(win, color, (x_pos, y_pos, col_widths[0], 32), border_radius=5)
        pygame.draw.rect(win, BLACK, (x_pos, y_pos, col_widths[0], 32), 2, border_radius=5)
        name_surf = FONT_MEDIUM.render(algo_name, True, WHITE)
        win.blit(name_surf, (x_pos + 10, y_pos + 5))
        x_pos += col_widths[0] + 8
        
        # Values
        optimal_text = " YES" if data['is_optimal'] else " NO"
        optimal_color = GREEN if data['is_optimal'] else RED
        
        values = [
            str(data['path_length']) if data['path_length'] else "N/A",
            str(data['nodes_explored']),
            f"{data['time']*1000:.2f}",
            optimal_text,
            f"{data['efficiency']:.1f}%"
        ]
        
        for i, value in enumerate(values):
            text_color = optimal_color if i == 3 else BLACK
            
            pygame.draw.rect(win, WHITE, (x_pos, y_pos, col_widths[i+1], 32), border_radius=5)
            pygame.draw.rect(win, BLACK, (x_pos, y_pos, col_widths[i+1], 32), 2, border_radius=5)
            value_surf = FONT_SMALL.render(value, True, text_color)
            value_rect = value_surf.get_rect(center=(x_pos + col_widths[i+1]//2, y_pos + 16))
            win.blit(value_surf, value_rect)
            x_pos += col_widths[i+1] + 8
        
        y_pos += 40


def calculate_efficiency(runners):
    """Calculate potential efficiency based on current paths (assuming A* is optimal)"""
    # Simply use A* path length as reference if available
    optimal_len = 0
    
    # Kumpulkan hasil
    results = {}
    
    for r in runners:
        if r.name == "A*" and r.finished and r.path:
            optimal_len = len(r.path)
            break
            
    # Fallback to JPS or Greedy... or just 0
    if optimal_len == 0:
        for r in runners:
            if r.finished and r.path:
                optimal_len = len(r.path)
                break
    
    for r in runners:
        is_optimal = False
        efficiency = 0
        path_len = len(r.path) if r.path else 0
        
        if r.finished and path_len > 0 and optimal_len > 0:
            is_optimal = (path_len == optimal_len)
            path_quality = optimal_len / path_len
            exploration_efficiency = optimal_len / len(r.explored) if len(r.explored) > 0 else 0
            efficiency = path_quality * exploration_efficiency * 100
            
        results[r.name] = {
            "path": r.path,
            "explored": r.explored,
            "time": r.elapsed_time,
            "color": BLUE if r.name == "JPS" else (PURPLE if r.name == "A*" else ORANGE),
            "path_length": path_len if r.finished else None,
            "nodes_explored": len(r.explored),
            "is_optimal": is_optimal,
            "efficiency": efficiency,
            "mouse_pos": r.mouse_pos # Add mouse pos
        }
    return results, optimal_len

def main():
    global WIDTH, HEIGHT, WIN
    clock = pygame.time.Clock()
    maze = generate_maze()
    start = (0, 0)
    goal = (ROWS-1, COLS-1)
    
    # State flags
    is_running = False
    
    # Initialize runners
    runners = [
        JPSRunner(maze, start, goal, "JPS"),
        AStarRunner(maze, start, goal, "A*"),
        GreedyRunner(maze, start, goal, "Greedy")
    ]
    
    print("="*70)
    print("MAZE ALGORITHM COMPARISON - ANIMATED")
    print("="*70)
    
    # Buttons
    button_y = HEIGHT - 50 # Bottom buttons
    button_width = 180
    button_height = 45
    spacing = 20
    
    # Adjust button layout
    total_width_btns = button_width * 3 + spacing * 2
    btn_x = (WIDTH - total_width_btns) // 2
    
    btn_start = Button(btn_x, button_y, button_width, button_height, " Start (S)", GREEN, (150, 255, 150))
    btn_new_maze = Button(btn_x + button_width + spacing, button_y, button_width, button_height, 
                          "New Maze (SPACE)", PURPLE, (220, 150, 255))
    btn_quit = Button(btn_x + (button_width + spacing)*2, button_y, button_width, button_height, 
                      "Quit (ESC)", RED, (255, 150, 150))
    
    frame_count = 0
    run = True
    while run:
        clock.tick(60)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                elif event.key == pygame.K_s:
                    if not is_running:
                        is_running = True
                        for r in runners:
                            if not r.initialized:
                                r.initialize()
                elif event.key == pygame.K_SPACE:
                    maze = generate_maze()
                    runners = [
                        JPSRunner(maze, start, goal, "JPS"),
                        AStarRunner(maze, start, goal, "A*"),
                        GreedyRunner(maze, start, goal, "Greedy")
                    ]
                    is_running = False
                    print("\nNEW MAZE GENERATED")
            
            if btn_start.handle_event(event):
                if not is_running:
                    is_running = True
                    for r in runners:
                        if not r.initialized:
                            r.initialize()
            
            if btn_new_maze.handle_event(event):
                maze = generate_maze()
                runners = [
                    JPSRunner(maze, start, goal, "JPS"),
                    AStarRunner(maze, start, goal, "A*"),
                    GreedyRunner(maze, start, goal, "Greedy")
                ]
                is_running = False
                print("\nNEW MAZE GENERATED")
            
            if btn_quit.handle_event(event):
                run = False

            if event.type == pygame.VIDEORESIZE:
                WIDTH, HEIGHT = event.w, event.h
                WIN = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
            
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F11:
                is_fullscreen = WIN.get_flags() & pygame.FULLSCREEN
                if is_fullscreen:
                    WIN = pygame.display.set_mode((1100, 700), pygame.RESIZABLE)
                else:
                    WIN = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
                WIDTH, HEIGHT = WIN.get_size()

        # Update dynamic layout variables based on current window size
        WIDTH, HEIGHT = WIN.get_size()
        
        # Recalculate positions
        button_y = HEIGHT - 50
        total_width_btns = button_width * 3 + spacing * 2
        btn_x = (WIDTH - total_width_btns) // 2
        
        btn_start.rect.topleft = (btn_x, button_y)
        btn_new_maze.rect.topleft = (btn_x + button_width + spacing, button_y)
        btn_quit.rect.topleft = (btn_x + (button_width + spacing)*2, button_y)

        # Logic Update: Single step per frame for animation
        if is_running:
            active_runners = [r for r in runners if not r.traversal_complete]
            if not active_runners:
                is_running = False # All done
            
            # 1. Search Phase: Fast (multiple steps per frame)
            steps_per_frame = 5 
            for _ in range(steps_per_frame):
                for r in active_runners:
                    if not r.finished:
                        r.step()
            
            # 2. Movement Phase: Slow (1 step per N frames)
            frame_count += 1
            if frame_count % 3 == 0: # Move mouse every 3 frames (~20 steps/sec)
                for r in active_runners:
                    if r.finished:
                        r.move_mouse_step()

        # Update results for display
        results, optimal_len = calculate_efficiency(runners)
        
        WIN.fill(LIGHT_BLUE)
        
        # Title
        title = FONT_TITLE.render("Maze Algorithm Comparison", True, BLACK)
        WIN.blit(title, (WIDTH//2 - title.get_width()//2, 18))
        
        # Instructions
        inst = FONT_SMALL.render("Press START to run comparison | SPACE for new maze | ESC to quit", True, DARK_GRAY)
        WIN.blit(inst, (WIDTH//2 - inst.get_width()//2, 65))
        
        # Calculate maze positions - 3 MAZE SEJAJAR
        maze_width = COLS * CELL_SIZE
        spacing_maze = 65
        total_width = 3 * maze_width + 2 * spacing_maze
        start_x = (WIDTH - total_width) // 2
        
        # Title centering
        WIN.blit(title, (WIDTH//2 - title.get_width()//2, 18))
        WIN.blit(inst, (WIDTH//2 - inst.get_width()//2, 65))
        
        # Draw 3 mazes
        
        # Helper for stats
        def get_stats(name):
            d = results[name]
            return [
                f"Path: {d['path_length'] if d['path_length'] else '...'} steps",
                f"Explored: {d['nodes_explored']} nodes",
                f"Time: {d['time']*1000:.2f} ms",
                f"{'✓ Optimal' if d['is_optimal'] else ('-' if not d['path_length'] else ' NO')}"
            ]
            
        # 1. JPS
        jps_x = start_x
        draw_single_maze(WIN, maze, jps_x, MAZE_OFFSET_Y, 
                        results['JPS']['explored'], results['JPS']['path'], "JPS", BLUE, [], results['JPS']['mouse_pos'])
        
        # 2. A*
        astar_x = jps_x + maze_width + spacing_maze
        draw_single_maze(WIN, maze, astar_x, MAZE_OFFSET_Y,
                        results['A*']['explored'], results['A*']['path'], "A* (A-Star)", PURPLE, [], results['A*']['mouse_pos'])
        
        # 3. Greedy
        greedy_x = astar_x + maze_width + spacing_maze
        draw_single_maze(WIN, maze, greedy_x, MAZE_OFFSET_Y,
                        results['Greedy']['explored'], results['Greedy']['path'], "Greedy Best-First", ORANGE, [], results['Greedy']['mouse_pos'])
        
        # Draw comparison table
        draw_comparison_table(WIN, results, optimal_len)
        
        # Draw buttons
        btn_start.draw(WIN)
        btn_new_maze.draw(WIN)
        btn_quit.draw(WIN)
        
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
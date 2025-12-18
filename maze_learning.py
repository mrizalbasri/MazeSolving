import pygame
import random
import heapq
import time
from collections import defaultdict

pygame.init()

# Window Settings
WIDTH, HEIGHT = 1100, 700
try:
    WIN = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
except:
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(" POV Tikus - Maze Learning Simulation")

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
FOG_COLOR = (15, 15, 25)

# Maze Settings
ROWS, COLS = 30, 30
CELL_SIZE = 15
MAZE_OFFSET_X = 50
MAZE_OFFSET_Y = 80
FOV_RADIUS = 4

# Fonts
FONT_LARGE = pygame.font.Font(None, 48)
FONT_MEDIUM = pygame.font.Font(None, 32)
FONT_SMALL = pygame.font.Font(None, 24)
FONT_TINY = pygame.font.Font(None, 20)

class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.walls = {'top': True, 'right': True, 'bottom': True, 'left': True}
        self.visited = False

def draw_mouse(win, x, y, size=8):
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

def draw_cheese(win, x, y, size=8):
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

def is_visible(pos, target_pos, fov_radius):
    """Check if target is visible from position"""
    dist = abs(target_pos[0] - pos[0]) + abs(target_pos[1] - pos[1])
    return dist <= fov_radius

class RatAgent:
    def __init__(self, algorithm='adaptive'):
        self.algorithm = algorithm
        self.position = (0, 0)
        self.goal = (ROWS-1, COLS-1)
        self.visited = set([self.position])
        self.path = [(0, 0)]
        self.run_number = 1
        self.step_count = 0
        self.backtrack_count = 0
        self.completed = False
        
        # === Flood Fill-specific attributes ===
        if self.algorithm == 'adaptive':
            # Peta internal: simpan tembok yang diketahui
            self.known_walls = set()  # {(r, c, direction), ...}
            # Flood values: jarak ke goal berdasarkan peta diketahui
            self.flood_values = [[float('inf')] * COLS for _ in range(ROWS)]
            self._initialize_flood()
            # Distance from start for visualization
            self.distance_from_start = [[float('inf')] * COLS for _ in range(ROWS)]
            self.distance_from_start[self.position[0]][self.position[1]] = 0
        # ======================================

    def _initialize_flood(self):
        """Inisialisasi awal flood fill (asumsi tidak ada tembok)"""
        from collections import deque
        self.flood_values = [[float('inf')] * COLS for _ in range(ROWS)]
        queue = deque()
        gr, gc = self.goal
        self.flood_values[gr][gc] = 0
        queue.append((gr, gc))
        
        while queue:
            r, c = queue.popleft()
            current = self.flood_values[r][c]
            for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and self.flood_values[nr][nc] == float('inf'):
                    self.flood_values[nr][nc] = current + 1
                    queue.append((nr, nc))

    def _update_known_walls(self, maze):
        """Perbarui peta internal dengan tembok yang terlihat di posisi saat ini"""
        r, c = self.position
        cell = maze[r][c]
        
        # Periksa 4 arah
        if r > 0 and cell.walls['top']:
            self.known_walls.add((r, c, 'top'))
            self.known_walls.add((r-1, c, 'bottom'))
        if r < ROWS-1 and cell.walls['bottom']:
            self.known_walls.add((r, c, 'bottom'))
            self.known_walls.add((r+1, c, 'top'))
        if c > 0 and cell.walls['left']:
            self.known_walls.add((r, c, 'left'))
            self.known_walls.add((r, c-1, 'right'))
        if c < COLS-1 and cell.walls['right']:
            self.known_walls.add((r, c, 'right'))
            self.known_walls.add((r, c+1, 'left'))

    def _recompute_flood_fill(self):
        """Hitung ulang flood fill berdasarkan peta tembok yang diketahui"""
        from collections import deque
        self.flood_values = [[float('inf')] * COLS for _ in range(ROWS)]
        queue = deque()
        gr, gc = self.goal
        self.flood_values[gr][gc] = 0
        queue.append((gr, gc))
        
        while queue:
            r, c = queue.popleft()
            current_val = self.flood_values[r][c]
            
            # Cek 4 arah
            directions = [
                (-1, 0, 'top', 'bottom'),
                (1, 0, 'bottom', 'top'),
                (0, -1, 'left', 'right'),
                (0, 1, 'right', 'left')
            ]
            
            for dr, dc, dir_here, dir_neighbor in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS:
                    # Cek apakah ada tembok di antara (r,c) dan (nr,nc)
                    if (r, c, dir_here) not in self.known_walls:
                        if self.flood_values[nr][nc] == float('inf'):
                            self.flood_values[nr][nc] = current_val + 1
                            queue.append((nr, nc))

    def get_next_move(self, maze):
        if self.position == self.goal:
            return None

        if self.algorithm == 'adaptive':
            # Update peta dengan tembok terbaru
            self._update_known_walls(maze)
            # Hitung ulang flood fill
            self._recompute_flood_fill()
            
            r, c = self.position
            best_move = None
            best_value = float('inf')
            
            # Coba 4 arah
            if r > 0 and (r, c, 'top') not in self.known_walls:
                if self.flood_values[r-1][c] < best_value:
                    best_value = self.flood_values[r-1][c]
                    best_move = (r-1, c)
            if r < ROWS-1 and (r, c, 'bottom') not in self.known_walls:
                if self.flood_values[r+1][c] < best_value:
                    best_value = self.flood_values[r+1][c]
                    best_move = (r+1, c)
            if c > 0 and (r, c, 'left') not in self.known_walls:
                if self.flood_values[r][c-1] < best_value:
                    best_value = self.flood_values[r][c-1]
                    best_move = (r, c-1)
            if c < COLS-1 and (r, c, 'right') not in self.known_walls:
                if self.flood_values[r][c+1] < best_value:
                    best_value = self.flood_values[r][c+1]
                    best_move = (r, c+1)
            
            return best_move

        elif self.algorithm == 'pledge':
            valid_moves = get_neighbors(maze, self.position)
            if not valid_moves:
                return None
            unvisited = [m for m in valid_moves if m not in self.visited]
            if unvisited:
                unvisited.sort(key=lambda m: heuristic(m, self.goal))
                return unvisited[0]
            else:
                return random.choice(valid_moves)

        else:  # tremaux
            valid_moves = get_neighbors(maze, self.position)
            if not valid_moves:
                return None
            unvisited = [m for m in valid_moves if m not in self.visited]
            if unvisited:
                unvisited.sort(key=lambda m: heuristic(m, self.goal))
                return unvisited[0]
            else:
                visit_counts = [(m, self.path.count(m)) for m in valid_moves]
                visit_counts.sort(key=lambda x: x[1])
                return visit_counts[0][0]

    def move(self, maze):
        next_pos = self.get_next_move(maze)
        if next_pos is None:
            if self.position == self.goal:
                self.completed = True
            return False

        was_visited = next_pos in self.visited
        if was_visited:
            self.backtrack_count += 1

        # Update distance from start
        if self.algorithm == 'adaptive' and hasattr(self, 'distance_from_start'):
            current_dist = self.distance_from_start[self.position[0]][self.position[1]]
            new_dist = current_dist + 1
            if new_dist < self.distance_from_start[next_pos[0]][next_pos[1]]:
                self.distance_from_start[next_pos[0]][next_pos[1]] = new_dist

        self.position = next_pos
        self.visited.add(next_pos)
        self.path.append(next_pos)
        self.step_count += 1

        if self.position == self.goal:
            self.completed = True
            return False

        return True

    def reset_for_new_run(self):
        self.position = (0, 0)
        self.visited = set([self.position])
        self.path = [(0, 0)]
        self.step_count = 0
        self.backtrack_count = 0
        self.completed = False
        self.run_number += 1
        
        # Reset flood fill untuk run baru
        if self.algorithm == 'adaptive':
            # Do NOT clear known_walls here! Preserve memory.
            # self.known_walls.clear() 
            self._recompute_flood_fill() # Recalculate based on KNOWN walls

    def clear_memory(self):
        """Manual memory clear"""
        if self.algorithm == 'adaptive':
            self.known_walls.clear()
            self._initialize_flood()

def draw_pov_maze(win, maze, agent, offset_x, offset_y):
    """Draw maze with rat's POV - Fog of War"""
    
    # Background
    maze_bg = pygame.Rect(offset_x-5, offset_y-5, COLS*CELL_SIZE+10, ROWS*CELL_SIZE+10)
    pygame.draw.rect(win, FOG_COLOR, maze_bg)
    pygame.draw.rect(win, BLACK, maze_bg, 3)
    
    current_pos = agent.position
    
    # Draw cells with fog of war
    for row in maze:
        for cell in row:
            cell_pos = (cell.row, cell.col)
            x = cell.col * CELL_SIZE + offset_x
            y = cell.row * CELL_SIZE + offset_y
            
            if is_visible(current_pos, cell_pos, FOV_RADIUS):
                # Visible area
                pygame.draw.rect(win, WHITE, (x, y, CELL_SIZE, CELL_SIZE))
                
                # Highlight visited cells
                if cell_pos in agent.visited:
                    if agent.algorithm == 'adaptive':
                        # Gunakan warna berdasarkan flood value (opsional)
                        pygame.draw.rect(win, BLUE, (x+2, y+2, CELL_SIZE-4, CELL_SIZE-4))
                        s = pygame.Surface((CELL_SIZE-4, CELL_SIZE-4))
                        s.set_alpha(80)
                        s.fill(BLUE)
                        win.blit(s, (x+2, y+2))
                    else:
                        # Untuk pledge/tremaux: highlight kuning muda
                        pygame.draw.rect(win, (255, 255, 200), (x+2, y+2, CELL_SIZE-4, CELL_SIZE-4))
                
                # Draw walls
                wall_thickness = 2
                if cell.walls['top']:
                    pygame.draw.line(win, DARK_GRAY, (x, y), (x + CELL_SIZE, y), wall_thickness)
                if cell.walls['right']:
                    pygame.draw.line(win, DARK_GRAY, (x + CELL_SIZE, y), (x + CELL_SIZE, y + CELL_SIZE), wall_thickness)
                if cell.walls['bottom']:
                    pygame.draw.line(win, DARK_GRAY, (x, y + CELL_SIZE), (x + CELL_SIZE, y + CELL_SIZE), wall_thickness)
                if cell.walls['left']:
                    pygame.draw.line(win, DARK_GRAY, (x, y), (x, y + CELL_SIZE), wall_thickness)
                

                # Tampilkan jarak dari start (untuk adaptive)
                if agent.algorithm == 'adaptive' and hasattr(agent, 'distance_from_start'):
                    val = agent.distance_from_start[cell.row][cell.col]
                    if val != float('inf'):
                        text = FONT_TINY.render(str(int(val)), True, (0, 0, 100))
                        text_rect = text.get_rect(center=(x + CELL_SIZE//2, y + CELL_SIZE//2))
                        win.blit(text, text_rect)
            else:
                # Fog area
                pygame.draw.rect(win, FOG_COLOR, (x, y, CELL_SIZE, CELL_SIZE))
    
    # FOV circle
    fov_x = current_pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
    fov_y = current_pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
    fov_pixel_radius = FOV_RADIUS * CELL_SIZE
    pygame.draw.circle(win, (100, 200, 255), (fov_x, fov_y), fov_pixel_radius, 2)
    
    # Draw path (only visible parts)
    if len(agent.path) > 1:
        for i in range(len(agent.path) - 1):
            pos = agent.path[i]
            next_pos = agent.path[i + 1]
            
            if is_visible(current_pos, pos, FOV_RADIUS):
                x1 = pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
                y1 = pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
                x2 = next_pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
                y2 = next_pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
                pygame.draw.line(win, ORANGE, (x1, y1), (x2, y2), 3)
    
    # Mouse (always visible)
    mouse_x = current_pos[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
    mouse_y = current_pos[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
    draw_mouse(win, mouse_x, mouse_y, 9)
    
    # Cheese (if visible)
    if is_visible(current_pos, agent.goal, FOV_RADIUS):
        goal_x = agent.goal[1] * CELL_SIZE + offset_x + CELL_SIZE // 2
        goal_y = agent.goal[0] * CELL_SIZE + offset_y + CELL_SIZE // 2
        draw_cheese(win, goal_x, goal_y, 9)

def draw_stats_panel(win, agent, run_metrics, x, y, width, height):
    """Draw statistics panel"""
    pygame.draw.rect(win, WHITE, (x, y, width, height), border_radius=10)
    pygame.draw.rect(win, BLACK, (x, y, width, height), 3, border_radius=10)
    
    # Title
    title = FONT_MEDIUM.render(" STATISTICS", True, BLACK)
    win.blit(title, (x + 20, y + 15))
    
    y_offset = y + 60
    
    # Current run stats
    stats = [
        f"Run #{agent.run_number}",
        f"Algorithm: {agent.algorithm.upper()}",
        f"Steps: {agent.step_count}",
        f"Explored: {len(agent.visited)} cells",
        f"Backtracks: {agent.backtrack_count}",
        f"Position: ({agent.position[0]}, {agent.position[1]})",
        f"Status: {' COMPLETED!' if agent.completed else ' Exploring...'}"
    ]
    
    # Add known walls count for adaptive algorithm
    if agent.algorithm == 'adaptive' and hasattr(agent, 'known_walls'):
        stats.insert(5, f"Known walls: {len(agent.known_walls)}")
    
    for stat in stats:
        color = GREEN if "COMPLETED" in stat else BLACK
        text = FONT_SMALL.render(stat, True, color)
        win.blit(text, (x + 20, y_offset))
        y_offset += 30
    
    # Previous runs comparison
    if len(run_metrics) > 1:
        y_offset += 20
        comp_title = FONT_MEDIUM.render(" IMPROVEMENT", True, BLACK)
        win.blit(comp_title, (x + 20, y_offset))
        y_offset += 40
        
        for i, metrics in enumerate(run_metrics[-3:], start=max(1, len(run_metrics)-2)):
            run_text = f"Run {i}: {metrics['steps']} steps"
            if i > 1:
                prev = run_metrics[i-2]
                improvement = ((prev['steps'] - metrics['steps']) / prev['steps'] * 100)
                arrow = "↓" if improvement > 0 else "↑"
                run_text += f" ({arrow}{abs(improvement):.1f}%)"
            
            color = GREEN if i < len(run_metrics) and i > 1 and run_metrics[i-2]['steps'] > metrics['steps'] else BLACK
            text = FONT_SMALL.render(run_text, True, color)
            win.blit(text, (x + 20, y_offset))
            y_offset += 28

def main():
    global WIDTH, HEIGHT, WIN
    clock = pygame.time.Clock()
    maze = generate_maze()
    
    # Select algorithm
    algorithm = 'adaptive'  # Change to 'pledge' or 'tremaux'
    agent = RatAgent(algorithm)
    
    run_metrics = []
    is_running = False
    auto_speed = 10  # frames per move
    frame_count = 0
    
    # Buttons
    button_y = HEIGHT - 80
    btn_start = Button(50, button_y, 180, 50, "▶ Start (S)", GREEN, (150, 255, 150))
    btn_pause = Button(250, button_y, 180, 50, "⏸ Pause (P)", ORANGE, (255, 200, 100))
    btn_reset = Button(450, button_y, 180, 50, " New Run (R)", BLUE, (150, 200, 255))
    btn_maze = Button(650, button_y, 180, 50, " New Maze (M)", PURPLE, (220, 150, 255))
    btn_algo = Button(850, button_y, 200, 50, f" {algorithm.upper()}", GRAY, (200, 200, 200))
    btn_quit = Button(1070, button_y, 180, 50, " Quit (ESC)", RED, (255, 150, 150))
    
    run = True
    while run:
        clock.tick(60)
        frame_count += 1
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    run = False
                elif event.key == pygame.K_s:
                    is_running = True
                elif event.key == pygame.K_p:
                    is_running = False
                elif event.key == pygame.K_r:
                    if agent.completed:
                        run_metrics.append({
                            'steps': agent.step_count,
                            'explored': len(agent.visited),
                            'backtracks': agent.backtrack_count
                        })
                    agent.reset_for_new_run()
                    is_running = False
                elif event.key == pygame.K_c:
                    agent.clear_memory()
                    print("Memory Cleared!")
                elif event.key == pygame.K_m:
                    maze = generate_maze()
                    agent = RatAgent(algorithm)
                    # Agent sudah di-reinit, jadi run_number otomatis 1 lagi karena RatAgent.__init__
                    run_metrics = []
                    is_running = False
            
            if btn_start.handle_event(event):
                is_running = True
            if btn_pause.handle_event(event):
                is_running = False
            if btn_reset.handle_event(event):
                if agent.completed:
                    run_metrics.append({
                        'steps': agent.step_count,
                        'explored': len(agent.visited),
                        'backtracks': agent.backtrack_count
                    })
                agent.reset_for_new_run()
                is_running = False
            if btn_maze.handle_event(event):
                maze = generate_maze()
                agent = RatAgent(algorithm)
                # Agent init resets run_number to 1
                run_metrics = []
                is_running = False
            if btn_algo.handle_event(event):
                algos = ['adaptive', 'pledge', 'tremaux']
                current_idx = algos.index(algorithm)
                algorithm = algos[(current_idx + 1) % len(algos)]
                agent = RatAgent(algorithm)
                run_metrics = []
                is_running = False
                btn_algo.text = f" {algorithm.upper()}"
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

        # Update dynamic variables
        WIDTH, HEIGHT = WIN.get_size()
        
        # Update Button Positions
        button_y = HEIGHT - 60
        # Distribute buttons evenly
        btn_width = 150 
        spacing = 15
        total_btn_width = 6 * btn_width + 5 * spacing
        start_x = (WIDTH - total_btn_width) // 2
        
        btn_start.rect = pygame.Rect(start_x, button_y, btn_width, 40)
        btn_pause.rect = pygame.Rect(start_x + (btn_width+spacing)*1, button_y, btn_width, 40)
        btn_reset.rect = pygame.Rect(start_x + (btn_width+spacing)*2, button_y, btn_width, 40)
        btn_maze.rect = pygame.Rect(start_x + (btn_width+spacing)*3, button_y, btn_width, 40)
        btn_algo.rect = pygame.Rect(start_x + (btn_width+spacing)*4, button_y, btn_width, 40)
        btn_quit.rect = pygame.Rect(start_x + (btn_width+spacing)*5, button_y, btn_width, 40)
        
        # Auto move
        if is_running and not agent.completed and frame_count % auto_speed == 0:
            agent.move(maze)
        
        # Draw
        WIN.fill(LIGHT_BLUE)
        
        # Title
        title = FONT_LARGE.render(" POV TIKUS - Maze Learning", True, BLACK)
        WIN.blit(title, (WIDTH//2 - title.get_width()//2, 20))
        
        # Instructions
        inst = FONT_SMALL.render(f"FOV: {FOV_RADIUS} | 'C' to Clear Memory | Dark=Unexplored | Blue=Visited", True, BLACK)
        WIN.blit(inst, (WIDTH//2 - inst.get_width()//2, 80))
        
        # Draw maze
        draw_pov_maze(WIN, maze, agent, MAZE_OFFSET_X, MAZE_OFFSET_Y)
        
        # Draw stats panel
        stats_x = MAZE_OFFSET_X + COLS * CELL_SIZE + 40
        stats_width = WIDTH - stats_x - 30
        draw_stats_panel(WIN, agent, run_metrics, stats_x, MAZE_OFFSET_Y, stats_width, 600)
        
        # Draw buttons
        btn_start.draw(WIN)
        btn_pause.draw(WIN)
        btn_reset.draw(WIN)
        btn_maze.draw(WIN)
        btn_algo.draw(WIN)
        btn_quit.draw(WIN)
        
        pygame.display.flip()
    
    pygame.quit()

if __name__ == "__main__":
    main()
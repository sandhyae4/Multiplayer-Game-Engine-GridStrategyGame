import random
import json
from datetime import datetime

class GameEngine:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.grid = [[0 for _ in range(width)] for _ in range(height)]
        self.players = {}
        self.target = (width // 2, height // 2)
        self.current_turn = 'player1'
        self.game_over = False
        self.winner = None
        self.move_history = []
        self.generate_obstacles()
    
    def generate_obstacles(self, count=30):
        placed = 0
        while placed < count:
            x, y = random.randint(0, self.width - 1), random.randint(0, self.height - 1)
            if (x, y) != (0, 0) and (x, y) != (self.width - 1, self.height - 1) and (x, y) != self.target:
                if self.grid[y][x] == 0:
                    self.grid[y][x] = -1
                    placed += 1
    
    def add_player(self, player_id, position):
        self.players[player_id] = position
    
    def is_valid_move(self, from_pos, to_pos):
        if not (0 <= to_pos[0] < self.width and 0 <= to_pos[1] < self.height):
            return False
        if self.grid[to_pos[1]][to_pos[0]] == -1:
            return False
        if to_pos in self.players.values():
            return False
        dx = abs(to_pos[0] - from_pos[0])
        dy = abs(to_pos[1] - from_pos[1])
        return dx <= 1 and dy <= 1 and (dx + dy) > 0
    
    def move_player(self, player_id, to_pos):
        if player_id not in self.players:
            return False
        if self.current_turn != player_id or self.game_over:
            return False
        
        from_pos = self.players[player_id]
        if not self.is_valid_move(from_pos, to_pos):
            return False
        
        self.players[player_id] = to_pos
        self.move_history.append({'player': player_id, 'from': from_pos, 'to': to_pos, 'turn': len(self.move_history)})
        
        if to_pos == self.target:
            self.game_over = True
            self.winner = player_id
        
        self.current_turn = 'player2' if player_id == 'player1' else 'player1'
        return True
    
    def get_state(self):
        return {
            'grid': self.grid,
            'players': self.players,
            'target': self.target,
            'current_turn': self.current_turn,
            'game_over': self.game_over,
            'winner': self.winner
        }
    
    def get_neighbors(self, pos):
        neighbors = []
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx, ny = pos[0] + dx, pos[1] + dy
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if self.grid[ny][nx] != -1:
                        neighbors.append((nx, ny))
        return neighbors
    
    def save_replay(self, filename='game_replay.json'):
        replay_data = {
            'width': self.width,
            'height': self.height,
            'grid': self.grid,
            'target': self.target,
            'move_history': self.move_history,
            'winner': self.winner,
            'timestamp': datetime.now().isoformat()
        }
        with open(filename, 'w') as f:
            json.dump(replay_data, f, indent=2)

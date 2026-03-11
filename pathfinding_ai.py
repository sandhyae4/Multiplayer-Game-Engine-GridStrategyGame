import heapq

class PathfindingAI:
    def __init__(self, game_engine):
        self.engine = game_engine
    
    def heuristic(self, pos1, pos2):
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def a_star(self, start, goal):
        frontier = [(0, start)]
        came_from = {start: None}
        cost_so_far = {start: 0}
        
        while frontier:
            _, current = heapq.heappop(frontier)
            
            if current == goal:
                break
            
            for next_pos in self.engine.get_neighbors(current):
                new_cost = cost_so_far[current] + 1
                if next_pos not in cost_so_far or new_cost < cost_so_far[next_pos]:
                    cost_so_far[next_pos] = new_cost
                    priority = new_cost + self.heuristic(goal, next_pos)
                    heapq.heappush(frontier, (priority, next_pos))
                    came_from[next_pos] = current
        
        if goal not in came_from:
            return None
        
        path = []
        current = goal
        while current != start:
            path.append(current)
            current = came_from[current]
        path.reverse()
        return path
    
    def get_best_move(self, player_id):
        if player_id not in self.engine.players:
            return None
        
        current_pos = self.engine.players[player_id]
        target = self.engine.target
        
        path = self.a_star(current_pos, target)
        if path and len(path) > 0:
            return path[0]
        
        neighbors = self.engine.get_neighbors(current_pos)
        if neighbors:
            return min(neighbors, key=lambda p: self.heuristic(p, target))
        
        return None
    
    def get_strategic_move(self, player_id, opponent_id):
        best_move = self.get_best_move(player_id)
        if not best_move:
            return None
        
        if opponent_id in self.engine.players:
            opponent_pos = self.engine.players[opponent_id]
            current_pos = self.engine.players[player_id]
            
            neighbors = self.engine.get_neighbors(current_pos)
            if neighbors:
                scored_moves = []
                for move in neighbors:
                    dist_to_goal = self.heuristic(move, self.engine.target)
                    dist_from_opponent = self.heuristic(move, opponent_pos)
                    future_options = len(self.engine.get_neighbors(move))
                    score = -dist_to_goal + dist_from_opponent * 0.1 + future_options * 0.05
                    scored_moves.append((score, move))
                
                return max(scored_moves, key=lambda x: x[0])[1]
        
        return best_move
    
    def dijkstra(self, start):
        distances = {start: 0}
        frontier = [(0, start)]
        
        while frontier:
            current_dist, current = heapq.heappop(frontier)
            
            if current_dist > distances.get(current, float('inf')):
                continue
            
            for next_pos in self.engine.get_neighbors(current):
                new_dist = current_dist + 1
                if new_dist < distances.get(next_pos, float('inf')):
                    distances[next_pos] = new_dist
                    heapq.heappush(frontier, (new_dist, next_pos))
        
        return distances

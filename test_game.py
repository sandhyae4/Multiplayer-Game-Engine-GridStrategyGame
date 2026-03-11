import unittest
from game_engine import GameEngine
from pathfinding_ai import PathfindingAI

class TestGameEngine(unittest.TestCase):
    def setUp(self):
        self.engine = GameEngine(width=10, height=10)
        self.engine.grid = [[0 for _ in range(10)] for _ in range(10)]
        self.engine.add_player('player1', (0, 0))
        self.engine.add_player('player2', (9, 9))
    
    def test_initialization(self):
        self.assertEqual(self.engine.width, 10)
        self.assertEqual(self.engine.height, 10)
        self.assertEqual(self.engine.target, (5, 5))
        self.assertEqual(self.engine.current_turn, 'player1')
        self.assertFalse(self.engine.game_over)
    
    def test_valid_move(self):
        self.assertTrue(self.engine.is_valid_move((0, 0), (1, 0)))
        self.assertTrue(self.engine.is_valid_move((0, 0), (1, 1)))
        self.assertTrue(self.engine.is_valid_move((0, 0), (0, 1)))
    
    def test_invalid_move(self):
        self.assertFalse(self.engine.is_valid_move((0, 0), (2, 0)))
        self.assertFalse(self.engine.is_valid_move((0, 0), (-1, 0)))
        self.assertFalse(self.engine.is_valid_move((0, 0), (0, 10)))
    
    def test_move_player(self):
        result = self.engine.move_player('player1', (1, 0))
        self.assertTrue(result)
        self.assertEqual(self.engine.players['player1'], (1, 0))
        self.assertEqual(self.engine.current_turn, 'player2')
    
    def test_win_condition(self):
        self.engine.players['player1'] = (4, 5)
        self.engine.move_player('player1', (5, 5))
        self.assertTrue(self.engine.game_over)
        self.assertEqual(self.engine.winner, 'player1')
    
    def test_obstacle_blocking(self):
        self.engine.grid[0][1] = -1
        self.assertFalse(self.engine.is_valid_move((0, 0), (1, 0)))
    
    def test_get_neighbors(self):
        neighbors = self.engine.get_neighbors((5, 5))
        self.assertEqual(len(neighbors), 8)
        
        corner_neighbors = self.engine.get_neighbors((0, 0))
        self.assertEqual(len(corner_neighbors), 3)

class TestPathfindingAI(unittest.TestCase):
    def setUp(self):
        self.engine = GameEngine(width=10, height=10)
        self.engine.grid = [[0 for _ in range(10)] for _ in range(10)]
        self.engine.add_player('player1', (0, 0))
        self.engine.add_player('player2', (9, 9))
        self.ai = PathfindingAI(self.engine)
    
    def test_heuristic(self):
        dist = self.ai.heuristic((0, 0), (3, 4))
        self.assertEqual(dist, 7)
    
    def test_a_star_path(self):
        path = self.ai.a_star((0, 0), (2, 2))
        self.assertIsNotNone(path)
        self.assertEqual(path[-1], (2, 2))
    
    def test_get_best_move(self):
        move = self.ai.get_best_move('player1')
        self.assertIsNotNone(move)
        self.assertTrue(self.engine.is_valid_move((0, 0), move))
    
    def test_dijkstra(self):
        distances = self.ai.dijkstra((0, 0))
        self.assertEqual(distances[(0, 0)], 0)
        self.assertGreater(distances[(5, 5)], 0)
    
    def test_strategic_move(self):
        move = self.ai.get_strategic_move('player1', 'player2')
        self.assertIsNotNone(move)

class TestReplaySystem(unittest.TestCase):
    def test_save_replay(self):
        engine = GameEngine(width=10, height=10)
        engine.grid = [[0 for _ in range(10)] for _ in range(10)]
        engine.add_player('player1', (0, 0))
        engine.add_player('player2', (9, 9))
        engine.move_player('player1', (1, 1))
        
        engine.save_replay('test_replay.json')
        
        import json
        import os
        self.assertTrue(os.path.exists('test_replay.json'))
        
        with open('test_replay.json', 'r') as f:
            data = json.load(f)
        
        self.assertEqual(len(data['move_history']), 1)
        self.assertEqual(data['width'], 10)
        
        os.remove('test_replay.json')

if __name__ == '__main__':
    unittest.main()

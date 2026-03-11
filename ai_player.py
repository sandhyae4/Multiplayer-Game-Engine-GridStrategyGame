import time
from client import GameClient
from pathfinding_ai import PathfindingAI
from game_engine import GameEngine

class AIPlayer:
    def __init__(self):
        self.client = GameClient()
        self.ai = None
    
    def play(self):
        print("AI Player connecting to server...")
        self.client.connect()
        
        print("Waiting for game to start...")
        while not self.client.game_state:
            time.sleep(0.5)
        
        temp_engine = GameEngine()
        temp_engine.grid = self.client.game_state['grid']
        temp_engine.target = tuple(self.client.game_state['target'])
        self.ai = PathfindingAI(temp_engine)
        
        print(f"AI Player {self.client.player_id} ready!")
        
        while self.client.running and not self.client.is_game_over():
            if self.client.is_my_turn():
                time.sleep(0.5)
                
                temp_engine.players = {k: tuple(v) for k, v in self.client.game_state['players'].items()}
                
                opponent_id = 'player2' if self.client.player_id == 'player1' else 'player1'
                best_move = self.ai.get_strategic_move(self.client.player_id, opponent_id)
                
                if best_move:
                    print(f"AI {self.client.player_id} moving to {best_move}")
                    self.client.send_move(best_move)
            else:
                time.sleep(0.5)
        
        if self.client.game_state and self.client.game_state.get('game_over'):
            winner = self.client.game_state.get('winner')
            if winner == self.client.player_id:
                print(f"🎉 AI {self.client.player_id} WON!")
            else:
                print(f"AI {self.client.player_id} lost.")
        
        self.client.disconnect()

if __name__ == '__main__':
    ai_player = AIPlayer()
    ai_player.play()

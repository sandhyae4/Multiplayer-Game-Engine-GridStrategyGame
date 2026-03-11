import time
import os
from client import GameClient

class HumanPlayer:
    def __init__(self):
        self.client = GameClient()
        self.last_move = None
    
    def display_grid(self):
        if not self.client.game_state:
            return
        
        os.system('cls' if os.name == 'nt' else 'clear')
        state = self.client.game_state
        grid = state['grid']
        players = state['players']
        target = tuple(state['target'])
        
        print("\n  ", end="")
        for x in range(len(grid[0])):
            print(x % 10, end="")
        print()
        
        for y in range(len(grid)):
            print(f"{y:2d} ", end="")
            for x in range(len(grid[0])):
                pos = (x, y)
                if pos == self.last_move:
                    print("●", end="")
                elif pos in players.values():
                    for pid, ppos in players.items():
                        if tuple(ppos) == pos:
                            print("1" if pid == "player1" else "2", end="")
                            break
                elif pos == target:
                    print("★", end="")
                elif grid[y][x] == -1:
                    print("█", end="")
                else:
                    print("·", end="")
            print()
        
        print(f"\nYou are: {self.client.player_id}")
        print(f"Current turn: {state.get('current_turn', 'N/A')}")
        if state.get('game_over'):
            print(f"\n🎉 GAME OVER! Winner: {state.get('winner')}")
    
    def get_move_input(self):
        print("\nControls: w/a/s/d (move), q/e/z/c (diagonals), h (help), x (exit)")
        move = input("Your move: ").strip().lower()
        
        moves = {
            'w': (0, -1), 's': (0, 1), 'a': (-1, 0), 'd': (1, 0),
            'q': (-1, -1), 'e': (1, -1), 'z': (-1, 1), 'c': (1, 1)
        }
        
        if move == 'x':
            return None
        elif move == 'h':
            print("\nw=up, s=down, a=left, d=right")
            print("q=up-left, e=up-right, z=down-left, c=down-right")
            input("Press Enter...")
            return 'help'
        elif move in moves:
            return moves[move]
        else:
            print("Invalid input!")
            time.sleep(1)
            return 'invalid'
    
    def play(self):
        print("Connecting to server...")
        self.client.connect()
        
        print("Waiting for game to start...")
        while not self.client.game_state:
            time.sleep(0.5)
        
        while self.client.running and not self.client.is_game_over():
            self.display_grid()
            
            if self.client.is_my_turn():
                move_delta = self.get_move_input()
                
                if move_delta is None:
                    break
                elif move_delta in ['help', 'invalid']:
                    continue
                
                current_pos = self.client.get_my_position()
                if current_pos:
                    new_pos = (current_pos[0] + move_delta[0], current_pos[1] + move_delta[1])
                    self.client.send_move(new_pos)
                    self.last_move = new_pos
            else:
                print("\nWaiting for opponent...")
                time.sleep(1)
        
        self.display_grid()
        print("\nGame ended. Disconnecting...")
        self.client.disconnect()

if __name__ == '__main__':
    player = HumanPlayer()
    player.play()

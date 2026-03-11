import json
import time
import os
import sys

class ReplayViewer:
    def __init__(self, replay_file='game_replay.json'):
        self.replay_file = replay_file
        self.replay_data = None
    
    def load_replay(self):
        try:
            with open(self.replay_file, 'r') as f:
                self.replay_data = json.load(f)
            return True
        except FileNotFoundError:
            print(f"Replay file '{self.replay_file}' not found!")
            return False
    
    def display_state(self, player_positions, last_move=None):
        os.system('cls' if os.name == 'nt' else 'clear')
        
        grid = self.replay_data['grid']
        target = tuple(self.replay_data['target'])
        
        print("\n  ", end="")
        for x in range(len(grid[0])):
            print(x % 10, end="")
        print()
        
        for y in range(len(grid)):
            print(f"{y:2d} ", end="")
            for x in range(len(grid[0])):
                pos = (x, y)
                if pos == last_move:
                    print("●", end="")
                elif pos in player_positions.values():
                    for pid, ppos in player_positions.items():
                        if ppos == pos:
                            print("1" if pid == "player1" else "2", end="")
                            break
                elif pos == target:
                    print("★", end="")
                elif grid[y][x] == -1:
                    print("█", end="")
                else:
                    print("·", end="")
            print()
    
    def play_replay(self):
        if not self.replay_data:
            return
        
        print("Playing replay...\n")
        time.sleep(1)
        
        player_positions = {'player1': (0, 0), 'player2': (self.replay_data['width'] - 1, self.replay_data['height'] - 1)}
        
        self.display_state(player_positions)
        print("\nStarting positions")
        time.sleep(2)
        
        for move in self.replay_data['move_history']:
            player_positions[move['player']] = tuple(move['to'])
            self.display_state(player_positions, tuple(move['to']))
            print(f"\nTurn {move['turn'] + 1}: {move['player']} moves to {move['to']}")
            time.sleep(1)
        
        print(f"\n🎉 Winner: {self.replay_data['winner']}")
        print(f"Total moves: {len(self.replay_data['move_history'])}")
    
    def show_statistics(self):
        if not self.replay_data:
            return
        
        print("\n=== Game Statistics ===\n")
        print(f"Timestamp: {self.replay_data['timestamp']}")
        print(f"Grid size: {self.replay_data['width']}x{self.replay_data['height']}")
        print(f"Winner: {self.replay_data['winner']}")
        print(f"Total moves: {len(self.replay_data['move_history'])}")
        
        player1_moves = [m for m in self.replay_data['move_history'] if m['player'] == 'player1']
        player2_moves = [m for m in self.replay_data['move_history'] if m['player'] == 'player2']
        
        print(f"\nPlayer 1 moves: {len(player1_moves)}")
        print(f"Player 2 moves: {len(player2_moves)}")
        
        if player1_moves:
            final_p1 = tuple(player1_moves[-1]['to'])
            print(f"Player 1 final position: {final_p1}")
        
        if player2_moves:
            final_p2 = tuple(player2_moves[-1]['to'])
            print(f"Player 2 final position: {final_p2}")
    
    def run(self):
        if not self.load_replay():
            return
        
        while True:
            print("\n=== Replay Viewer ===")
            print("1. Play replay")
            print("2. Show statistics")
            print("3. Exit")
            
            choice = input("\nChoice: ").strip()
            
            if choice == '1':
                self.play_replay()
            elif choice == '2':
                self.show_statistics()
            elif choice == '3':
                break
            else:
                print("Invalid choice!")
            
            input("\nPress Enter to continue...")

if __name__ == '__main__':
    replay_file = sys.argv[1] if len(sys.argv) > 1 else 'game_replay.json'
    viewer = ReplayViewer(replay_file)
    viewer.run()

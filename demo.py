from game_engine import GameEngine
from pathfinding_ai import PathfindingAI
import time
import os
import sys

# Fix encoding for Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def display_grid(engine, last_move=None):
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("\n  ", end="")
    for x in range(engine.width):
        print(x % 10, end="")
    print()
    
    for y in range(engine.height):
        print(f"{y:2d} ", end="")
        for x in range(engine.width):
            pos = (x, y)
            if pos == last_move:
                print("●", end="")
            elif pos in engine.players.values():
                for pid, ppos in engine.players.items():
                    if ppos == pos:
                        print("1" if pid == "player1" else "2", end="")
                        break
            elif pos == engine.target:
                print("★", end="")
            elif engine.grid[y][x] == -1:
                print("#", end="")
            else:
                print(".", end="")
        print()
    
    print(f"\nCurrent turn: {engine.current_turn}")
    print(f"Player 1: {engine.players['player1']}")
    print(f"Player 2: {engine.players['player2']}")

def main():
    print("=== Multiplayer Grid Strategy Game - Demo ===\n")
    print("Starting AI vs AI game...\n")
    time.sleep(2)
    
    # Initialize game
    engine = GameEngine(width=20, height=20)
    engine.add_player('player1', (0, 0))
    engine.add_player('player2', (engine.width - 1, engine.height - 1))
    
    ai = PathfindingAI(engine)
    
    display_grid(engine)
    print("\nStarting positions set!")
    time.sleep(2)
    
    move_count = 0
    
    # Game loop
    while not engine.game_over and move_count < 100:
        current_player = engine.current_turn
        opponent = 'player2' if current_player == 'player1' else 'player1'
        
        # AI calculates best move
        best_move = ai.get_strategic_move(current_player, opponent)
        
        if best_move:
            engine.move_player(current_player, best_move)
            display_grid(engine, best_move)
            print(f"\n{current_player} moves to {best_move}")
            move_count += 1
            time.sleep(0.5)
        else:
            print(f"{current_player} has no valid moves!")
            break
    
    # Game over
    display_grid(engine)
    print(f"\n{'='*50}")
    print(f"🎉 GAME OVER! Winner: {engine.winner}")
    print(f"Total moves: {move_count}")
    print(f"{'='*50}\n")
    
    # Save replay
    engine.save_replay()
    print("Replay saved to 'game_replay.json'")
    print("\nRun 'python replay_viewer.py' to view the replay!")

if __name__ == '__main__':
    main()

# Multiplayer Grid Strategy Game Engine

A real-time multiplayer grid-based strategy game with pathfinding AI, replay system, and turn-based gameplay. Race to the center of the grid while avoiding obstacles!

## 🎮 Features

- **Real-time Multiplayer**: 2 players compete in real-time
- **Pathfinding AI**: A* algorithm for intelligent AI opponents
- **Turn-based Gameplay**: Players take turns moving on the grid
- **Replay System**: Record and replay entire games
- **Obstacle Avoidance**: Navigate around randomly placed obstacles
- **Grid-based Movement**: 8-directional movement (including diagonals)
- **Win Condition**: First player to reach the center wins

## 📁 Project Structure

```
multiplayer-game-engine/
├── server.py           # Multiplayer game server
├── client.py           # Base client class
├── game_engine.py      # Core game logic and grid management
├── pathfinding_ai.py   # A* pathfinding and AI logic
├── play_game.py        # Human player client
├── ai_player.py        # AI player client
├── replay_viewer.py    # Replay viewer and statistics
├── test_game.py        # Test suite
└── README.md           # Documentation
```

## 🚀 Quick Start

### 1. Start the Server

```bash
python server.py
```

The server will wait for 2 players to connect.

### 2. Connect Players

**Option A: Two Human Players**

In separate terminals:
```bash
# Terminal 2
python play_game.py

# Terminal 3
python play_game.py
```

**Option B: Human vs AI**

```bash
# Terminal 2 - Human player
python play_game.py

# Terminal 3 - AI player
python ai_player.py
```

**Option C: AI vs AI**

```bash
# Terminal 2
python ai_player.py

# Terminal 3
python ai_player.py
```

### 3. Play the Game

**Controls (Human Player):**
- `w` - Move up
- `s` - Move down
- `a` - Move left
- `d` - Move right
- `q` - Move up-left (diagonal)
- `e` - Move up-right (diagonal)
- `z` - Move down-left (diagonal)
- `c` - Move down-right (diagonal)
- `h` - Show help
- `x` - Exit

**Objective:** Be the first to reach the center (★) of the grid!

## 🎬 Replay System

After a game finishes, a replay is automatically saved to `game_replay.json`.

### View Replay

```bash
python replay_viewer.py
```

Options:
1. **Play replay** - Watch the game with animation
2. **Show statistics** - View game stats and player performance

### Custom Replay File

```bash
python replay_viewer.py my_game.json
```

## 🤖 AI Features

### Pathfinding Algorithms

1. **A* Algorithm**: Finds optimal path to target
2. **Dijkstra's Algorithm**: Calculates distances to all reachable cells
3. **Strategic AI**: Considers opponent position and future moves

### AI Behavior

- Finds shortest path to center using A*
- Avoids obstacles automatically
- Makes optimal moves each turn
- Can be used for single-player practice

## 🎯 Game Rules

1. **Grid**: 20x20 grid with random obstacles
2. **Starting Positions**:
   - Player 1: Top-left corner (0, 0)
   - Player 2: Bottom-right corner (19, 19)
3. **Target**: Center of grid (10, 10)
4. **Movement**: 8 directions (including diagonals)
5. **Turns**: Players alternate turns
6. **Win Condition**: First to reach center wins
7. **Obstacles**: Cannot move through obstacles (█)

## 📊 Game Display

```
  0123456789...
 0 1·········★
 1 ·█·█······
 2 ··········
 ...
19 ·········2

Legend:
· = Empty space
█ = Obstacle
1 = Player 1
2 = Player 2
★ = Target (center)
● = Last move highlight
```

## 🔧 Configuration

### Server Configuration

Edit `server.py`:
```python
server = MultiplayerServer(
    host='127.0.0.1',  # Server IP
    port=5555           # Server port
)
```

### Game Configuration

Edit `game_engine.py`:
```python
def __init__(self, width=20, height=20):
    # Change grid size
    self.width = width
    self.height = height
```

## 📡 Network Protocol

Communication uses JSON over TCP sockets.

### Message Types

**Client → Server:**
```json
{"type": "move", "to_pos": [x, y]}
{"type": "ai_move"}
{"type": "get_state"}
```

**Server → Client:**
```json
{"type": "connection", "player_id": "player1"}
{"type": "game_start", "game_state": {...}}
{"type": "move_update", "player": "player1", "to_pos": [x, y]}
{"type": "game_end", "winner": "player1"}
```

## 🧪 Testing

Run the test suite:
```bash
python test_game.py
```

Tests include:
- Game engine initialization
- Movement validation
- Pathfinding algorithms
- Win condition detection
- Replay system

## 📈 Advanced Features

### Strategic AI

The AI considers multiple factors:
- Distance to goal (primary)
- Distance from opponent
- Number of future move options
- Obstacle avoidance

### Replay Statistics

View detailed game statistics:
- Game duration
- Total moves per player
- Move distribution
- Final positions
- Winner information

## 🎓 Code Examples

### Custom Client

```python
from client import GameClient

client = GameClient()
client.connect()

# Wait for your turn
while not client.is_my_turn():
    time.sleep(0.5)

# Make a move
current_pos = client.get_my_position()
new_pos = (current_pos[0] + 1, current_pos[1])
client.send_move(new_pos)
```

### Custom AI

```python
from pathfinding_ai import PathfindingAI
from game_engine import GameEngine

engine = GameEngine()
ai = PathfindingAI(engine)

# Get best move
best_move = ai.get_best_move('player1')

# Get strategic move
strategic_move = ai.get_strategic_move('player1', 'player2')
```

## 🐛 Troubleshooting

**Connection Refused:**
- Make sure server is running first
- Check firewall settings
- Verify correct host/port

**Game Not Starting:**
- Need exactly 2 players connected
- Wait for both players to join

**Invalid Move:**
- Check if it's your turn
- Ensure move is adjacent (8 directions)
- Cannot move through obstacles or other players

## 🚀 Future Enhancements

- [ ] Multiple game modes
- [ ] Power-ups and special abilities
- [ ] Larger grids and more players
- [ ] Web-based UI
- [ ] Matchmaking system
- [ ] Leaderboards
- [ ] Tournament mode

## 📝 License

MIT License - Free for educational and commercial use

## 👥 Contributors

Group Project - Multiplayer Game Engine

---

**Enjoy the game! 🎮**

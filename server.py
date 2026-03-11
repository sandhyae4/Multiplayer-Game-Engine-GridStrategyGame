import socket
import json
import threading
from game_engine import GameEngine

import utils.transport
import utils.session
class MultiplayerServer:
    def __init__(self, host='127.0.0.1', port=5555):
        self.host = host
        self.port = port
        self.server = None
        self.clients = {}
        self.engine = GameEngine()
        self.engine.add_player('player1', (0, 0))
        self.engine.add_player('player2', (self.engine.width - 1, self.engine.height - 1))
    
    def start(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server.bind((self.host, self.port))
        self.server.listen(2)
        print(f"Server started on {self.host}:{self.port}")
        
        while len(self.clients) < 2:
            client_socket, addr = self.server.accept()
            player_id = f"player{len(self.clients) + 1}"
            self.clients[player_id] = client_socket
            print(f"{player_id} connected from {addr}")
            
            self.send_to_client(player_id, {'type': 'connection', 'player_id': player_id})
        
        print("Both players connected. Starting game...")
        self.broadcast({'type': 'game_start', 'game_state': self.engine.get_state()})
        
        for player_id in self.clients:
            threading.Thread(target=self.handle_client, args=(player_id,), daemon=True).start()
        
        while not self.engine.game_over:
            threading.Event().wait(0.1)
        
        self.broadcast({'type': 'game_end', 'winner': self.engine.winner})
        self.engine.save_replay()
        print(f"Game over! Winner: {self.engine.winner}")
    
    def handle_client(self, player_id):
        client_socket = self.clients[player_id]
        while not self.engine.game_over:
            try:
                data = client_socket.recv(4096).decode('utf-8')
                if not data:
                    break
                
                msg = json.loads(data)
                self.process_message(player_id, msg)
            except:
                break
    
    def process_message(self, player_id, msg):
        if msg['type'] == 'move':
            to_pos = tuple(msg['to_pos'])
            if self.engine.move_player(player_id, to_pos):
                self.broadcast({
                    'type': 'move_update',
                    'player': player_id,
                    'to_pos': to_pos,
                    'current_turn': self.engine.current_turn
                })
        elif msg['type'] == 'get_state':
            self.send_to_client(player_id, {'type': 'state', 'game_state': self.engine.get_state()})
    
    def send_to_client(self, player_id, msg):
        try:
            self.clients[player_id].send(json.dumps(msg).encode('utf-8'))
        except:
            pass
    
    def broadcast(self, msg):
        for player_id in self.clients:
            self.send_to_client(player_id, msg)

if __name__ == '__main__':
    server = MultiplayerServer()
    server.start()

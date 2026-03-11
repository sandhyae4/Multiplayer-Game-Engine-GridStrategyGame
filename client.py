import socket
import json
import threading

class GameClient:
    def __init__(self, host='127.0.0.1', port=5555):
        self.host = host
        self.port = port
        self.socket = None
        self.player_id = None
        self.game_state = None
        self.running = False
        self.lock = threading.Lock()
    
    def connect(self):
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((self.host, self.port))
        self.running = True
        
        threading.Thread(target=self.receive_messages, daemon=True).start()
        
        msg = self.receive_once()
        if msg and msg['type'] == 'connection':
            self.player_id = msg['player_id']
            print(f"Connected as {self.player_id}")
    
    def receive_once(self):
        try:
            data = self.socket.recv(4096).decode('utf-8')
            if data:
                return json.loads(data)
        except:
            pass
        return None
    
    def receive_messages(self):
        while self.running:
            try:
                data = self.socket.recv(4096).decode('utf-8')
                if not data:
                    break
                
                msg = json.loads(data)
                self.handle_message(msg)
            except:
                break
        self.running = False
    
    def handle_message(self, msg):
        with self.lock:
            if msg['type'] == 'game_start':
                self.game_state = msg['game_state']
            elif msg['type'] == 'move_update':
                if self.game_state:
                    self.game_state['players'][msg['player']] = msg['to_pos']
                    self.game_state['current_turn'] = msg['current_turn']
            elif msg['type'] == 'game_end':
                if self.game_state:
                    self.game_state['game_over'] = True
                    self.game_state['winner'] = msg['winner']
    
    def send_message(self, msg):
        try:
            self.socket.send(json.dumps(msg).encode('utf-8'))
        except:
            self.running = False
    
    def send_move(self, to_pos):
        self.send_message({'type': 'move', 'to_pos': to_pos})
    
    def request_state(self):
        self.send_message({'type': 'get_state'})
    
    def is_my_turn(self):
        with self.lock:
            return self.game_state and self.game_state.get('current_turn') == self.player_id
    
    def get_my_position(self):
        with self.lock:
            if self.game_state and self.player_id in self.game_state['players']:
                return tuple(self.game_state['players'][self.player_id])
        return None
    
    def is_game_over(self):
        with self.lock:
            return self.game_state and self.game_state.get('game_over', False)
    
    def disconnect(self):
        self.running = False
        if self.socket:
            self.socket.close()

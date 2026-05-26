from flask import Flask, request, jsonify, send_file
from flask_socketio import SocketIO, emit, join_room, leave_room, disconnect
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'p2p_chat_secret'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode="threading")

# Lưu trữ thông tin người dùng online
online_users = {}  # username: {'socket_id': sid, 'status': 'online'}
groups = {}  # group_id: {'name': str, 'members': [username]}
next_group_id = 1
offline_messages = {}  # username: [messages]

print("🚀 Starting P2P Chat Server...")
print("📡 Server will run at: http://localhost:5000")
print("💬 Open browser and go to: http://localhost:5000")

@app.route('/')
def index():
    return send_file('simple_client.html')

@app.route('/simple_client.html')
def client():
    return send_file('simple_client.html')

# API đăng nhập
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    
    if not username:
        return jsonify({'success': False, 'message': 'Username is required'}), 400
    
    if username in online_users:
        return jsonify({'success': False, 'message': 'Username already exists'}), 400
    
    online_users[username] = {'status': 'online'}
    return jsonify({'success': True, 'message': 'Login successful'})

# API đăng xuất
@app.route('/logout', methods=['POST'])
def logout():
    data = request.get_json()
    username = data.get('username')
    
    if username and username in online_users:
        del online_users[username]
        emit('user_left', {'username': username}, broadcast=True)
        return jsonify({'success': True, 'message': 'Logout successful'})
    
    return jsonify({'success': False, 'message': 'User not found'}), 400

# API lấy danh sách người dùng online
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify({'users': list(online_users.keys())})

# WebSocket events
@socketio.on('connect')
def handle_connect():
    print(f"Client connected: {request.sid}")

@socketio.on('disconnect')
def handle_disconnect():
    print(f"Client disconnected: {request.sid}")
    # Tìm và xóa user khỏi danh sách nếu họ disconnect
    for username, user_info in list(online_users.items()):
        if user_info.get('socket_id') == request.sid:
            del online_users[username]
            emit('user_left', {'username': username}, broadcast=True)
            break

@socketio.on('leave_chat')
def handle_leave_chat(data):
    username = data.get('username')
    if username and username in online_users:
        del online_users[username]
    emit('user_left', {'username': username}, broadcast=True)
    disconnect()

@socketio.on('join_chat')
def handle_join(data):
    username = data.get('username')
    if username and username in online_users:
        online_users[username]['socket_id'] = request.sid
        join_room('chat_room')
        emit('user_joined', {'username': username}, room='chat_room')
        print(f"{username} joined chat with socket {request.sid}")
        
        # Gửi tin nhắn offline (store-and-forward)
        if username in offline_messages and offline_messages[username]:
            emit('receive_offline_messages', {'messages': offline_messages[username]}, room=request.sid)
            offline_messages[username] = []  # Xóa sau khi đã gửi

# P2P Signaling - Server chỉ làm trung gian để trao đổi thông tin kết nối
@socketio.on('p2p_offer')
def handle_p2p_offer(data):
    """Nhận offer từ client A và chuyển cho client B"""
    target_user = data.get('target_user')
    offer = data.get('offer')
    from_user = data.get('from_user')
    
    if target_user in online_users:
        target_socket = online_users[target_user]['socket_id']
        emit('p2p_offer', {
            'offer': offer,
            'from_user': from_user
        }, room=target_socket)

@socketio.on('p2p_answer')
def handle_p2p_answer(data):
    """Nhận answer từ client B và chuyển cho client A"""
    target_user = data.get('target_user')
    answer = data.get('answer')
    from_user = data.get('from_user')
    
    if target_user in online_users:
        target_socket = online_users[target_user]['socket_id']
        emit('p2p_answer', {
            'answer': answer,
            'from_user': from_user
        }, room=target_socket)

@socketio.on('p2p_ice_candidate')
def handle_p2p_ice_candidate(data):
    """Nhận ICE candidate và chuyển cho client khác"""
    target_user = data.get('target_user')
    candidate = data.get('candidate')
    from_user = data.get('from_user')
    
    if target_user in online_users:
        target_socket = online_users[target_user]['socket_id']
        emit('p2p_ice_candidate', {
            'candidate': candidate,
            'from_user': from_user
        }, room=target_socket)

@socketio.on('p2p_request')
def handle_p2p_request(data):
    """Gửi yêu cầu kết nối P2P"""
    target_user = data.get('target_user')
    from_user = data.get('from_user')
    
    if target_user in online_users:
        target_socket = online_users[target_user]['socket_id']
        emit('p2p_request', {
            'from_user': from_user
        }, room=target_socket)

@socketio.on('p2p_response')
def handle_p2p_response(data):
    """Phản hồi yêu cầu kết nối P2P"""
    target_user = data.get('target_user')
    from_user = data.get('from_user')
    accepted = data.get('accepted')
    
    if target_user in online_users:
        target_socket = online_users[target_user]['socket_id']
        emit('p2p_response', {
            'from_user': from_user,
            'accepted': accepted
        }, room=target_socket)

@socketio.on('send_offline_message')
def handle_offline_message(data):
    """Lưu trữ tin nhắn cho user offline"""
    target_user = data.get('target_user')
    payload = data.get('payload')
    
    if target_user not in offline_messages:
        offline_messages[target_user] = []
        
    offline_messages[target_user].append(payload)
    print(f"Stored offline message for {target_user} from {payload.get('username')}")


# Group chat qua Socket.IO
@socketio.on('create_group')
def handle_create_group(data):
    global next_group_id
    creator = data.get('creator')
    members = data.get('members') or []
    group_name = (data.get('group_name') or '').strip()

    if not creator or creator not in online_users:
        emit('group_error', {'message': 'Bạn cần đăng nhập trước khi tạo nhóm'})
        return

    # Chỉ giữ user đang online, bỏ trùng và luôn thêm creator
    clean_members = []
    for member in [creator] + members:
        if member in online_users and member not in clean_members:
            clean_members.append(member)

    if len(clean_members) < 2:
        emit('group_error', {'message': 'Nhóm cần ít nhất 2 người'})
        return

    group_id = f"group_{next_group_id}"
    next_group_id += 1
    if not group_name:
        group_name = 'Nhóm: ' + ', '.join(clean_members)

    groups[group_id] = {
        'name': group_name,
        'members': clean_members
    }

    # Cho từng socket vào room riêng của nhóm và báo group_created
    for member in clean_members:
        socket_id = online_users.get(member, {}).get('socket_id')
        if socket_id:
            join_room(group_id, sid=socket_id)
            emit('group_created', {
                'group_id': group_id,
                'group_name': group_name,
                'members': clean_members,
                'creator': creator
            }, room=socket_id)

    print(f"Created group {group_id}: {group_name} -> {clean_members}")

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
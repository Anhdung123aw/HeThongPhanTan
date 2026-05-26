# P2P Chat Application

Ứng dụng chat P2P (Peer-to-Peer) với giao diện web hiện đại, hỗ trợ giao tiếp real-time và kết nối trực tiếp giữa các peers.

## Tính năng

- 🔐 **Đăng nhập/Đăng xuất**: Quản lý người dùng với username và IP
- 💬 **Chat công khai**: Gửi tin nhắn cho tất cả người dùng online
- 🔒 **Chat riêng tư**: Gửi tin nhắn riêng tư giữa hai người dùng
- 🚀 **Kết nối P2P**: Thiết lập kết nối trực tiếp giữa các peers sử dụng WebRTC
- 📡 **WebSocket**: Giao tiếp real-time với server signaling
- 👥 **Danh sách người dùng**: Hiển thị tất cả người dùng đang online
- 🎨 **Giao diện hiện đại**: UI/UX đẹp mắt và thân thiện

## Cài đặt

### Yêu cầu hệ thống

- Python 3.7+
- Trình duyệt web hiện đại hỗ trợ WebRTC

### Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### Chạy ứng dụng

```bash
python simple_server.py
```

Server sẽ chạy tại `http://localhost:5000`

Mở trình duyệt và truy cập `http://localhost:5000` hoặc `http://<IP-máy-chủ>:5000` từ máy khác trong cùng mạng để sử dụng ứng dụng.

## Cách sử dụng

### 1. Đăng nhập

- Nhập tên người dùng (username)
- Nhập địa chỉ IP (mặc định: 127.0.0.1)
- Nhấn "Đăng nhập"

### 2. Chat công khai

- Chọn "Tin nhắn công khai" trong dropdown
- Nhập tin nhắn và nhấn "Gửi"
- Tin nhắn sẽ được gửi đến tất cả người dùng online

### 3. Chat riêng tư

- Chọn "Tin nhắn riêng tư" trong dropdown
- Chọn người nhận từ danh sách
- Nhập tin nhắn và nhấn "Gửi"

### 4. Kết nối P2P

- Chọn người dùng từ dropdown "Chọn người dùng"
- Nhấn "Kết nối P2P"
- Chờ người dùng kia chấp nhận kết nối
- Sau khi kết nối thành công, có thể giao tiếp trực tiếp

## Kiến trúc

### Server (Flask + SocketIO)

- **Flask**: REST API cho đăng nhập/đăng xuất
- **SocketIO**: WebSocket server cho giao tiếp real-time
- **Signaling Server**: Hỗ trợ thiết lập kết nối WebRTC

### Client (HTML + JavaScript)

- **WebSocket Client**: Kết nối với server
- **WebRTC**: Thiết lập kết nối P2P
- **Modern UI**: Giao diện responsive và đẹp mắt

## API Endpoints

### REST API

- `POST /login`: Đăng nhập người dùng
- `POST /logout`: Đăng xuất người dùng
- `GET /peers`: Lấy danh sách người dùng online

### WebSocket Events

- `join`: Tham gia chat room
- `send_message`: Gửi tin nhắn
- `request_peer_connection`: Yêu cầu kết nối P2P
- `peer_connection_response`: Phản hồi yêu cầu P2P
- `offer/answer/ice_candidate`: WebRTC signaling

## Công nghệ sử dụng

- **Backend**: Python, Flask, Flask-SocketIO
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Real-time**: WebSocket, Socket.IO
- **P2P**: WebRTC, DataChannel
- **UI**: Modern CSS với gradients và animations

## Lưu ý

- Ứng dụng sử dụng STUN server của Google để NAT traversal
- Cần HTTPS để WebRTC hoạt động trong môi trường production
- Hỗ trợ kết nối P2P giữa các peers trong cùng mạng hoặc khác mạng

## Phát triển

Để phát triển thêm tính năng:

1. **File sharing**: Thêm WebRTC DataChannel cho chia sẻ file
2. **Video/Audio call**: Sử dụng WebRTC MediaStream
3. **Group chat**: Mở rộng signaling cho chat nhóm
4. **Encryption**: Thêm mã hóa end-to-end cho tin nhắn

## License

MIT License

python3 -m venv venv

source venv/bin/activate

pip install -r simple_requirements.txt

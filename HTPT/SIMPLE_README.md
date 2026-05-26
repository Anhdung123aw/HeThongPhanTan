# Simple Chat Server

Server chat đơn giản với các tính năng cơ bản: Login, Chat, Logout.

## Tính năng

- ✅ **Login**: Đăng nhập với username
- ✅ **Chat công khai**: Gửi tin nhắn real-time cho tất cả người dùng online
- ✅ **Chat riêng tư**: Gửi tin nhắn riêng tư cho người dùng cụ thể
- ✅ **Chọn người nhận**: Dropdown để chọn người dùng để nhắn tin riêng
- ✅ **Logout**: Đăng xuất khỏi hệ thống
- ✅ **Danh sách người dùng**: Hiển thị tất cả người dùng đang online
- ✅ **WebSocket**: Giao tiếp real-time
- ✅ **Tự động ngắt kết nối**: Khi tắt server, tất cả kết nối sẽ bị ngắt

## Cài đặt

### 1. Cài đặt dependencies

```bash
pip install -r simple_requirements.txt
```

### 2. Chạy server

**Cách 1: Sử dụng script (khuyến nghị)**

```bash
./start_server.sh
```

**Cách 2: Chạy thủ công**

```bash
source venv/bin/activate
python simple_server.py
```

Server sẽ chạy tại: `http://localhost:5000`

### 3. Mở client

Mở trình duyệt và truy cập: `http://localhost:5000`

Hoặc mở file `simple_client.html` trực tiếp trong trình duyệt.

## Cách sử dụng

1. **Đăng nhập**: Nhập tên người dùng và nhấn "Đăng nhập"
2. **Chat công khai**:
   - Chọn "Tin nhắn công khai"
   - Nhập tin nhắn và nhấn "Gửi" hoặc Enter
3. **Chat riêng tư**:
   - Chọn "Tin nhắn riêng tư"
   - Chọn người nhận từ dropdown
   - Nhập tin nhắn và nhấn "Gửi" hoặc Enter
4. **Đăng xuất**: Nhấn "Đăng xuất" để rời khỏi chat

## Kiến trúc

### Server (simple_server.py)

- **Flask**: REST API cho login/logout
- **Flask-SocketIO**: WebSocket server cho chat real-time
- **In-memory storage**: Lưu danh sách người dùng online

### Client (simple_client.html)

- **HTML/CSS/JavaScript**: Giao diện chat đơn giản
- **Socket.IO**: Kết nối WebSocket với server
- **Responsive design**: Giao diện đẹp và dễ sử dụng

## API Endpoints

### REST API

- `POST /login`: Đăng nhập
- `POST /logout`: Đăng xuất
- `GET /users`: Lấy danh sách người dùng online

### WebSocket Events

- `join_chat`: Tham gia chat room
- `send_message`: Gửi tin nhắn
- `new_message`: Nhận tin nhắn mới
- `user_joined`: Người dùng mới tham gia
- `user_left`: Người dùng rời khỏi chat

## Lưu ý

- Khi tắt server, tất cả kết nối sẽ bị ngắt
- Dữ liệu không được lưu trữ
- Hỗ trợ nhiều người dùng đồng thời
- Giao diện responsive

## Test

1. Mở nhiều tab trình duyệt
2. Đăng nhập với các tên khác nhau
3. Gửi tin nhắn và kiểm tra real-time
4. Tắt server và xem tất cả kết nối bị ngắt

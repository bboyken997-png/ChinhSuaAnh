# 📚 Hướng Dẫn Setup Chi Tiết - Bot Chỉnh Sửa Ảnh Telegram

## 📋 Mục Lục

1. [Yêu Cầu Hệ Thống](#yêu-cầu-hệ-thống)
2. [Cài Đặt Telegram Bot Token](#cài-đặt-telegram-bot-token)
3. [Cài Đặt Python và Dependencies](#cài-đặt-python-và-dependencies)
4. [Clone Repository](#clone-repository)
5. [Cấu Hình Ứng Dụng](#cấu-hình-ứng-dụng)
6. [Chạy Bot Locally](#chạy-bot-locally)
7. [Deploy Lên Server](#deploy-lên-server)
8. [Troubleshooting](#troubleshooting)

---

## 🖥️ Yêu Cầu Hệ Thống

### Tối Thiểu:
- **CPU**: Dual-core processor
- **RAM**: 512 MB
- **Storage**: 500 MB
- **Internet**: Kết nối ổn định

### Khuyến Nghị:
- **OS**: Ubuntu 20.04 LTS, macOS 12+, Windows 10/11
- **Python**: 3.8+
- **RAM**: 1-2 GB
- **Storage**: 1 GB

### Cài Đặt Python:

#### 🐧 Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git
python3 --version  # Kiểm tra phiên bản
```

#### 🍎 macOS:
```bash
# Cách 1: Dùng Homebrew
brew install python3 git
python3 --version

# Cách 2: Tải từ python.org
# https://www.python.org/downloads/
```

#### 🪟 Windows:
1. Tải từ: https://www.python.org/downloads/
2. Chạy installer và **✅ Tích chọn "Add Python to PATH"**
3. Mở Command Prompt và chạy:
```cmd
python --version
```

---

## 🔑 Cài Đặt Telegram Bot Token

### Bước 1: Tìm @BotFather Trên Telegram

1. Mở Telegram (hoặc https://web.telegram.org)
2. Tìm kiếm: `@BotFather`
3. Click vào kết quả đầu tiên

### Bước 2: Tạo Bot Mới

Gửi các lệnh này cho @BotFather theo thứ tự:

```
/start
/newbot
```

### Bước 3: Điền Thông Tin Bot

BotFather sẽ hỏi:

**❓ "Alright! New bot. How are we going to call it? Please choose a name for your bot."**
```
Trả lời ví dụ: ChinhSuaAnh Bot
```

**❓ "Good. Now let's choose a username for your bot."**
```
Trả lời ví dụ: ChinhSuaAnh_Bot
(Tên phải kết thúc bằng _bot, không có khoảng trắng)
```

### Bước 4: Sao Chép Token

@BotFather sẽ gửi tin nhắn có dạng:

```
🎉 Done! Congratulations on your new bot.
You will find it at t.me/ChinhSuaAnh_Bot. 
You can now add a description, about section and profile picture for your bot, 
see /help for a list of commands.

Use this token to access the HTTP API:
1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefgh

Keep your token secure and store it safely!
```

**⚠️ Sao chép cái token dài dạng:** `1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefgh`

---

## 📦 Cài Đặt Python và Dependencies

### Bước 1: Tạo Virtual Environment

Virtual Environment giúp cô lập các dependencies của project.

#### 🐧 Linux/macOS:
```bash
# Tạo virtual environment
python3 -m venv venv

# Kích hoạt
source venv/bin/activate

# Bạn sẽ thấy (venv) ở đầu terminal
```

#### 🪟 Windows (Command Prompt):
```cmd
# Tạo virtual environment
python -m venv venv

# Kích hoạt
venv\Scripts\activate

# Bạn sẽ thấy (venv) ở đầu
```

#### 🪟 Windows (PowerShell):
```powershell
# Cho phép chạy script
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Tạo và kích hoạt
python -m venv venv
venv\Scripts\Activate.ps1
```

### Bước 2: Cài Đặt Dependencies

```bash
# Đảm bảo virtual environment đã kích hoạt
pip install --upgrade pip

# Cài đặt các thư viện
pip install -r requirements.txt
```

**Output sẽ giống như:**
```
Collecting python-telegram-bot==20.3
  Downloading python_telegram_bot-20.3-py3-none-any.whl (1.2 MB)
Collecting Pillow==10.0.0
  Downloading Pillow-10.0.0-cp311-cp311-win_amd64.whl (2.5 MB)
...
Successfully installed python-telegram-bot-20.3 Pillow-10.0.0 opencv-python-4.8.1.78 numpy-1.24.3
```

---

## 📥 Clone Repository

### Bước 1: Chọn Thư Mục

Chọn nơi bạn muốn lưu project:

#### 🐧 Linux/macOS:
```bash
cd ~/projects  # hoặc thư mục bất kỳ
```

#### 🪟 Windows (Command Prompt):
```cmd
cd C:\Users\YourName\projects
```

### Bước 2: Clone Repository

```bash
git clone https://github.com/bboyken997-png/ChinhSuaAnh.git
cd ChinhSuaAnh
```

### Bước 3: Switch Sang Branch `telegram-bot-dev`

```bash
git checkout telegram-bot-dev
git pull origin telegram-bot-dev
```

### Bước 4: Kiểm Tra Các File

```bash
ls -la  # macOS/Linux
dir     # Windows
```

Bạn sẽ thấy các file:
```
bot.py
config.py
image_processor.py
requirements.txt
.env.example
README.md
```

---

## ⚙️ Cấu Hình Ứng Dụng

### Bước 1: Tạo File `.env`

```bash
cp .env.example .env
```

### Bước 2: Mở File `.env`

#### Trên macOS/Linux:
```bash
nano .env
# hoặc
vim .env
# hoặc
cat .env.example > .env
```

#### Trên Windows:
```
Dùng Notepad hoặc bất kỳ text editor
- Chuột phải → New → Text Document
- Đổi tên thành .env
- Double-click để mở
```

### Bước 3: Thêm Bot Token

File `.env` ban đầu:
```ini
TELEGRAM_BOT_TOKEN=your_bot_token_here
WEBHOOK_URL=your_webhook_url_here
LOG_LEVEL=INFO
```

**✏️ Sửa thành (thay thế token):**
```ini
TELEGRAM_BOT_TOKEN=1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefgh
WEBHOOK_URL=your_webhook_url_here
LOG_LEVEL=INFO
```

### Bước 4: Lưu File

- **macOS/Linux (nano)**: Press `Ctrl+O`, Enter, `Ctrl+X`
- **Windows**: Ctrl+S

### Bước 5: Kiểm Tra Cấu Hình

```bash
cat .env
```

Nên thấy:
```
TELEGRAM_BOT_TOKEN=1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefgh
WEBHOOK_URL=your_webhook_url_here
LOG_LEVEL=INFO
```

---

## 🎮 Chạy Bot Locally

### Bước 1: Đảm Bảo Virtual Environment Kích Hoạt

```bash
# Bạn sẽ thấy (venv) ở đầu terminal
# Nếu chưa, chạy:
source venv/bin/activate    # macOS/Linux
# hoặc
venv\Scripts\activate       # Windows
```

### Bước 2: Kiểm Tra Thư Mục Hiện Tại

```bash
pwd     # macOS/Linux
cd      # Windows
```

Đảm bảo bạn đang ở thư mục `ChinhSuaAnh`

### Bước 3: Chạy Bot

```bash
python bot.py
```

### Bước 4: Kiểm Tra Output

Bạn sẽ thấy:
```
2026-06-21 10:30:45,123 - bot - INFO - 🤖 Bot đang chạy...
```

Bot hiện đang **chạy và sẵn sàng nhận tin nhắn!**

### Bước 5: Test Bot Trên Telegram

1. Mở Telegram
2. Tìm bot bạn vừa tạo: `@ChinhSuaAnh_Bot`
3. Gửi `/start`
4. Nếu nhận được reply → ✅ **Bot hoạt động!**

### Bước 6: Dừng Bot

Trong terminal:
```bash
Ctrl+C
```

---

## 🌐 Deploy Lên Server

### Tùy Chọn 1: Deploy Lên Heroku (Miễn Phí)

#### Bước 1: Tạo Tài Khoản Heroku
- Truy cập: https://www.heroku.com
- Click "Sign up" → Điền thông tin → Verify email

#### Bước 2: Cài Đặt Heroku CLI

**macOS:**
```bash
brew install heroku
```

**Linux:**
```bash
curl https://cli-assets.heroku.com/install.sh | sh
```

**Windows:**
Tải từ: https://devcenter.heroku.com/articles/heroku-cli

#### Bước 3: Login Heroku

```bash
heroku login
# Sẽ mở browser để đăng nhập
```

#### Bước 4: Tạo Procfile

```bash
echo "worker: python bot.py" > Procfile
```

#### Bước 5: Tạo App Trên Heroku

```bash
heroku create your-bot-name
```

#### Bước 6: Set Environment Variables

```bash
heroku config:set TELEGRAM_BOT_TOKEN=1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefgh
```

#### Bước 7: Deploy

```bash
git add .
git commit -m "Deploy bot to Heroku"
git push heroku telegram-bot-dev:main
```

#### Bước 8: Chạy Bot

```bash
heroku ps:scale worker=1
```

Kiểm tra logs:
```bash
heroku logs --tail
```

---

### Tùy Chọn 2: Deploy Lên VPS (DigitalOcean, Linode, AWS)

#### Bước 1: Tạo VPS

Ví dụ DigitalOcean:
1. Truy cập: https://www.digitalocean.com
2. Tạo Droplet (Ubuntu 20.04)
3. Chọn kích thước ($5/tháng là đủ)

#### Bước 2: SSH Vào Server

```bash
ssh root@your_server_ip
```

#### Bước 3: Cập Nhật System

```bash
apt update
apt upgrade -y
apt install python3 python3-pip git -y
```

#### Bước 4: Clone Repository

```bash
cd /home
git clone https://github.com/bboyken997-png/ChinhSuaAnh.git
cd ChinhSuaAnh
git checkout telegram-bot-dev
```

#### Bước 5: Cài Dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Bước 6: Cấu Hình

```bash
cp .env.example .env
nano .env
# Thêm TELEGRAM_BOT_TOKEN
```

#### Bước 7: Chạy Bot Với Systemd

Tạo file `/etc/systemd/system/telegram-bot.service`:

```bash
sudo nano /etc/systemd/system/telegram-bot.service
```

Thêm nội dung:
```ini
[Unit]
Description=Telegram Image Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/home/ChinhSuaAnh
Environment="PATH=/home/ChinhSuaAnh/venv/bin"
ExecStart=/home/ChinhSuaAnh/venv/bin/python bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Bật service:
```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot

# Kiểm tra trạng thái
sudo systemctl status telegram-bot

# Xem logs
sudo journalctl -u telegram-bot -f
```

---

## 🐛 Troubleshooting

### ❌ Lỗi: "ModuleNotFoundError: No module named 'telegram'"

**Nguyên Nhân**: Virtual environment chưa kích hoạt hoặc dependencies chưa cài

**Giải Pháp**:
```bash
# 1. Kích hoạt virtual environment
source venv/bin/activate  # macOS/Linux
# hoặc
venv\Scripts\activate     # Windows

# 2. Kiểm tra các file được cài đặt
pip list

# 3. Nếu không có, cài lại
pip install -r requirements.txt
```

### ❌ Lỗi: "InvalidToken"

**Nguyên Nhân**: Token không đúng hoặc token hết hạn

**Giải Pháp**:
1. Kiểm tra lại token trong `.env`
2. Tạo bot mới từ @BotFather nếu token hết hạn
3. Paste token mới vào `.env`

### ❌ Lỗi: "ConnectionError"

**Nguyên Nhân**: Mất kết nối internet hoặc API Telegram không thể truy cập

**Giải Pháp**:
```bash
# 1. Kiểm tra kết nối internet
ping google.com

# 2. Thử restart bot
python bot.py

# 3. Kiểm tra logs để tìm lỗi cụ thể
# Bot sẽ in lỗi ra terminal
```

### ❌ Lỗi: "FileNotFoundError: [Errno 2] No such file or directory: '.env'"

**Nguyên Nhân**: File `.env` không tồn tại

**Giải Pháp**:
```bash
# 1. Kiểm tra xem file có tồn tại không
ls -la  # macOS/Linux
dir     # Windows

# 2. Nếu không, tạo từ template
cp .env.example .env

# 3. Thêm token
nano .env
```

### ❌ Bot Chạy Nhưng Không Trả Lời

**Nguyên Nhân**:
- Token không đúng
- Bot không được quyền gửi tin nhắn
- Firewall chặn kết nối

**Giải Pháp**:
```bash
# 1. Kiểm tra bot đã được add là admin chưa
# 2. Kiểm tra token trong .env
# 3. Xem logs: python bot.py

# 4. Test với curl (để kiểm tra token)
curl https://api.telegram.org/bot<TOKEN>/getMe
# Sẽ trả về thông tin bot nếu token đúng
```

### ❌ Lỗi: "PIL.UnidentifiedImageError"

**Nguyên Nhân**: Ảnh upload không phải format hỗ trợ hoặc ảnh bị lỗi

**Giải Pháp**:
1. Kiểm tra format ảnh (JPEG, PNG, BMP, GIF, WEBP)
2. Try convert ảnh sang format khác
3. Kiểm tra file ảnh không bị hỏng

### ❌ Ram/CPU Cao Khi Xử Lý Ảnh

**Nguyên Nhân**: Ảnh quá lớn

**Giải Pháp**:
1. Tăng giới hạn kích thước trong `config.py`
2. Hoặc downgrade ảnh trước khi upload

---

## ✅ Kiểm Tra Setup Thành Công

Chạy script test:

```bash
python -c "
import sys
print(f'✅ Python: {sys.version}')

try:
    import telegram
    print('✅ python-telegram-bot: OK')
except: print('❌ python-telegram-bot: FAILED')

try:
    from PIL import Image
    print('✅ Pillow: OK')
except: print('❌ Pillow: FAILED')

try:
    import cv2
    print('✅ opencv-python: OK')
except: print('❌ opencv-python: FAILED')

try:
    import numpy
    print('✅ numpy: OK')
except: print('❌ numpy: FAILED')

print('')
print('✅ Setup hoàn tất! Bạn có thể chạy: python bot.py')
"
```

---

## 🎯 Chế Độ Sản Xuất (Production)

### Cấu Hình Tối Ưu:

1. **Dùng Webhook thay Polling**:
   - Polling: Bot liên tục hỏi Telegram có tin mới không
   - Webhook: Telegram chủ động gửi tin đến bot

2. **Lưu Log**:
```python
# Thêm vào config.py
LOG_FILE = 'bot.log'
```

3. **Error Handling**:
   - Bot sẽ tự động restart nếu lỗi

4. **Rate Limiting**:
   - Tránh quá tải server

---

## 📞 Hỗ Trợ Thêm

Nếu gặp vấn đề:

1. Kiểm tra logs: `python bot.py`
2. Đọc error message cẩn thận
3. Google error message
4. Hỏi trên:
   - Stack Overflow
   - GitHub Issues
   - Python Telegram Bot Docs

---

## 📚 Tài Liệu Hữu Ích

- [Python Telegram Bot Docs](https://python-telegram-bot.readthedocs.io/)
- [Pillow Docs](https://pillow.readthedocs.io/)
- [OpenCV Docs](https://docs.opencv.org/)
- [Telegram Bot API](https://core.telegram.org/bots/api)

---

**🎉 Chúc bạn thành công! Happy coding!**

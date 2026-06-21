"""
Main Telegram Bot Module
Handles all bot interactions and user commands
"""
import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters, ConversationHandler
from config import TELEGRAM_BOT_TOKEN, DOWNLOAD_DIR, TEMP_DIR, LOG_LEVEL
from image_processor import ImageProcessor
import io
from pathlib import Path

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=LOG_LEVEL
)
logger = logging.getLogger(__name__)

# Conversation states
WAITING_FOR_IMAGE, EDITING_MODE, AWAITING_EDIT_PARAMS = range(3)
RESIZE, ROTATE, BRIGHTNESS, CONTRAST, SATURATION, SHARPNESS = range(6)
BLUR_RADIUS, TEXT_INPUT, WATERMARK_OPACITY = range(3)

# Store user sessions
user_sessions = {}


class BotSession:
    """Store user's current image processing session"""
    def __init__(self, user_id):
        self.user_id = user_id
        self.image_path = None
        self.processor = None
        self.original_image_path = None


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Start command - welcome message"""
    welcome_text = """
👋 Xin chào! Tôi là Bot Chỉnh Sửa Ảnh Photoshop

Tôi có thể giúp bạn:
✏️ Thay đổi kích thước ảnh
🔄 Xoay ảnh
🌟 Điều chỉnh độ sáng, tương phản, độ bão hòa
🎨 Áp dụng các bộ lọc (Blur, Edge Detect, Sepia, Grayscale)
✂️ Cắt ảnh
📝 Thêm chữ lên ảnh
💧 Thêm watermark
🔁 Lật ảnh
↩️ Hoàn tác thay đổi

Để bắt đầu, hãy gửi cho tôi một bức ảnh! 📸
    """
    await update.message.reply_text(welcome_text)
    return WAITING_FOR_IMAGE


async def handle_image(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle image upload"""
    user_id = update.effective_user.id
    
    # Create session if doesn't exist
    if user_id not in user_sessions:
        user_sessions[user_id] = BotSession(user_id)
    
    session = user_sessions[user_id]
    
    try:
        # Download image
        photo = update.message.photo[-1]
        file = await context.bot.get_file(photo.file_id)
        
        # Save image
        image_path = os.path.join(DOWNLOAD_DIR, f"{user_id}_{photo.file_id}.jpg")
        await file.download_to_drive(image_path)
        
        session.image_path = image_path
        session.original_image_path = image_path
        session.processor = ImageProcessor(image_path)
        
        # Get image info
        info = session.processor.get_info()
        info_text = f"""
📸 Ảnh đã được tải lên!

Thông tin ảnh:
- Kích thước: {info['width']} x {info['height']} px
- Định dạng: {info['mode']}

Hãy chọn chỉnh sửa nào bạn muốn:
        """
        
        keyboard = [
            [InlineKeyboardButton("📏 Thay đổi kích thước", callback_data='resize'),
             InlineKeyboardButton("🔄 Xoay ảnh", callback_data='rotate')],
            [InlineKeyboardButton("🌟 Độ sáng", callback_data='brightness'),
             InlineKeyboardButton("📊 Tương phản", callback_data='contrast')],
            [InlineKeyboardButton("🎨 Độ bão hòa", callback_data='saturation'),
             InlineKeyboardButton("✨ Độ sắc nét", callback_data='sharpness')],
            [InlineKeyboardButton("⚫ Xám hóa", callback_data='grayscale'),
             InlineKeyboardButton("☁️ Làm mờ", callback_data='blur')],
            [InlineKeyboardButton("🔍 Phát hiện cạnh", callback_data='edge'),
             InlineKeyboardButton("🟠 Sepia", callback_data='sepia')],
            [InlineKeyboardButton("✂️ Cắt ảnh", callback_data='crop'),
             InlineKeyboardButton("📝 Thêm chữ", callback_data='text')],
            [InlineKeyboardButton("💧 Watermark", callback_data='watermark'),
             InlineKeyboardButton("↔️ Lật ngang", callback_data='flip_h')],
            [InlineKeyboardButton("↕️ Lật dọc", callback_data='flip_v'),
             InlineKeyboardButton("↩️ Hoàn tác", callback_data='reset')],
            [InlineKeyboardButton("✅ Hoàn tất", callback_data='finish'),
             InlineKeyboardButton("❌ Hủy bỏ", callback_data='cancel')]
        ]
        
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(info_text, reply_markup=reply_markup)
        return EDITING_MODE
        
    except Exception as e:
        logger.error(f"Error handling image: {e}")
        await update.message.reply_text(f"❌ Lỗi khi xử lý ảnh: {str(e)}")
        return WAITING_FOR_IMAGE


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle button clicks"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    session = user_sessions.get(user_id)
    
    if not session or not session.processor:
        await query.edit_message_text("❌ Không tìm thấy session. Vui lòng gửi ảnh lại.")
        return WAITING_FOR_IMAGE
    
    choice = query.data
    
    # Handle different editing options
    if choice == 'resize':
        await query.edit_message_text(
            "📏 Hãy nhập kích thước mới (chiều rộng x chiều cao)\n"
            "Ví dụ: 800x600\n"
            "Để giữ tỷ lệ, nhập 0 cho một chiều: 800x0"
        )
        context.user_data['edit_type'] = 'resize'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'rotate':
        await query.edit_message_text(
            "🔄 Hãy nhập góc xoay (độ)\n"
            "Ví dụ: 90, 180, -45"
        )
        context.user_data['edit_type'] = 'rotate'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'brightness':
        await query.edit_message_text(
            "🌟 Hãy nhập hệ số độ sáng\n"
            "0.5 = tối hơn, 1.0 = bình thường, 1.5 = sáng hơn"
        )
        context.user_data['edit_type'] = 'brightness'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'contrast':
        await query.edit_message_text(
            "📊 Hãy nhập hệ số tương phản\n"
            "0.5 = giảm, 1.0 = bình thường, 1.5 = tăng"
        )
        context.user_data['edit_type'] = 'contrast'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'saturation':
        await query.edit_message_text(
            "🎨 Hãy nhập hệ số độ bão hòa\n"
            "0.5 = xám hơn, 1.0 = bình thường, 1.5 = bão hòa hơn"
        )
        context.user_data['edit_type'] = 'saturation'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'sharpness':
        await query.edit_message_text(
            "✨ Hãy nhập hệ số độ sắc nét\n"
            "0.5 = mờ hơn, 1.0 = bình thường, 1.5 = sắc nét hơn"
        )
        context.user_data['edit_type'] = 'sharpness'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'grayscale':
        session.processor.convert_to_grayscale()
        await query.edit_message_text("✅ Đã xám hóa ảnh!")
        return EDITING_MODE
    
    elif choice == 'blur':
        await query.edit_message_text(
            "☁️ Hãy nhập bán kính làm mờ\n"
            "Ví dụ: 5, 10, 15"
        )
        context.user_data['edit_type'] = 'blur'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'edge':
        session.processor.apply_edge_detect()
        await query.edit_message_text("✅ Đã phát hiện cạnh!")
        return EDITING_MODE
    
    elif choice == 'sepia':
        session.processor.apply_sepia()
        await query.edit_message_text("✅ Đã áp dụng hiệu ứng Sepia!")
        return EDITING_MODE
    
    elif choice == 'crop':
        await query.edit_message_text(
            "✂️ Hãy nhập tọa độ cắt (left,top,right,bottom)\n"
            "Ví dụ: 0,0,800,600"
        )
        context.user_data['edit_type'] = 'crop'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'text':
        await query.edit_message_text("📝 Hãy nhập văn bản bạn muốn thêm:")
        context.user_data['edit_type'] = 'text'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'watermark':
        await query.edit_message_text(
            "💧 Hãy gửi ảnh watermark\n"
            "(Ảnh sẽ được phóng to 20% chiều rộng ảnh gốc)"
        )
        context.user_data['edit_type'] = 'watermark'
        return AWAITING_EDIT_PARAMS
    
    elif choice == 'flip_h':
        session.processor.flip_horizontal()
        await query.edit_message_text("✅ Đã lật ảnh theo chiều ngang!")
        return EDITING_MODE
    
    elif choice == 'flip_v':
        session.processor.flip_vertical()
        await query.edit_message_text("✅ Đã lật ảnh theo chiều dọc!")
        return EDITING_MODE
    
    elif choice == 'reset':
        session.processor.reset()
        await query.edit_message_text("↩️ Đã hoàn tác tất cả thay đổi!")
        return EDITING_MODE
    
    elif choice == 'finish':
        return await finish_editing(update, context)
    
    elif choice == 'cancel':
        await query.edit_message_text("❌ Đã hủy bỏ. Gửi ảnh khác hoặc /start để bắt đầu lại.")
        return WAITING_FOR_IMAGE


async def handle_edit_params(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle parameter input for editing"""
    user_id = update.effective_user.id
    session = user_sessions.get(user_id)
    edit_type = context.user_data.get('edit_type')
    
    if not session or not session.processor:
        await update.message.reply_text("❌ Lỗi: Không tìm thấy session.")
        return WAITING_FOR_IMAGE
    
    try:
        if edit_type == 'resize':
            parts = update.message.text.split('x')
            width = int(parts[0].strip())
            height = int(parts[1].strip())
            session.processor.resize(width, height)
            await update.message.reply_text("✅ Đã thay đổi kích thước!")
        
        elif edit_type == 'rotate':
            angle = float(update.message.text)
            session.processor.rotate(angle)
            await update.message.reply_text(f"✅ Đã xoay {angle} độ!")
        
        elif edit_type == 'brightness':
            factor = float(update.message.text)
            session.processor.adjust_brightness(factor)
            await update.message.reply_text("✅ Đã điều chỉnh độ sáng!")
        
        elif edit_type == 'contrast':
            factor = float(update.message.text)
            session.processor.adjust_contrast(factor)
            await update.message.reply_text("✅ Đã điều chỉnh tương phản!")
        
        elif edit_type == 'saturation':
            factor = float(update.message.text)
            session.processor.adjust_saturation(factor)
            await update.message.reply_text("✅ Đã điều chỉnh độ bão hòa!")
        
        elif edit_type == 'sharpness':
            factor = float(update.message.text)
            session.processor.adjust_sharpness(factor)
            await update.message.reply_text("✅ Đã điều chỉnh độ sắc nét!")
        
        elif edit_type == 'blur':
            radius = int(update.message.text)
            session.processor.apply_blur(radius)
            await update.message.reply_text("✅ Đã làm mờ ảnh!")
        
        elif edit_type == 'crop':
            coords = update.message.text.split(',')
            left, top, right, bottom = map(int, coords)
            session.processor.crop(left, top, right, bottom)
            await update.message.reply_text("✅ Đã cắt ảnh!")
        
        elif edit_type == 'text':
            context.user_data['text_content'] = update.message.text
            await update.message.reply_text(
                "📍 Hãy nhập vị trí chữ (x,y)\n"
                "Ví dụ: 50,50"
            )
            context.user_data['edit_type'] = 'text_position'
            return AWAITING_EDIT_PARAMS
        
        elif edit_type == 'text_position':
            coords = update.message.text.split(',')
            x, y = map(int, coords)
            text = context.user_data.get('text_content', '')
            session.processor.add_text(text, (x, y))
            await update.message.reply_text("✅ Đã thêm chữ!")
        
        return EDITING_MODE
        
    except Exception as e:
        logger.error(f"Error processing edit params: {e}")
        await update.message.reply_text(f"❌ Lỗi: {str(e)}. Vui lòng thử lại!")
        return EDITING_MODE


async def handle_watermark_image(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle watermark image upload"""
    user_id = update.effective_user.id
    session = user_sessions.get(user_id)
    
    if not session or not session.processor:
        await update.message.reply_text("❌ Lỗi: Không tìm thấy session.")
        return WAITING_FOR_IMAGE
    
    try:
        # Download watermark image
        photo = update.message.photo[-1]
        file = await context.bot.get_file(photo.file_id)
        watermark_path = os.path.join(TEMP_DIR, f"{user_id}_watermark_{photo.file_id}.png")
        await file.download_to_drive(watermark_path)
        
        session.processor.add_watermark(watermark_path, opacity=0.5, position='bottom-right')
        await update.message.reply_text("✅ Đã thêm watermark!")
        
        return EDITING_MODE
        
    except Exception as e:
        logger.error(f"Error handling watermark: {e}")
        await update.message.reply_text(f"❌ Lỗi: {str(e)}")
        return EDITING_MODE


async def finish_editing(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Save and send edited image"""
    user_id = update.effective_user.id
    session = user_sessions.get(user_id)
    
    if not session or not session.processor:
        await update.callback_query.edit_message_text("❌ Lỗi: Không tìm thấy session.")
        return WAITING_FOR_IMAGE
    
    try:
        # Save edited image
        output_path = os.path.join(DOWNLOAD_DIR, f"{user_id}_edited_{session.image_path.split('/')[-1]}")
        session.processor.save(output_path)
        
        # Send image back
        with open(output_path, 'rb') as photo:
            await update.callback_query.message.reply_photo(
                photo=photo,
                caption="✅ Ảnh đã chỉnh sửa xong! Gửi ảnh khác hoặc /start để bắt đầu lại."
            )
        
        # Cleanup
        if os.path.exists(session.image_path):
            os.remove(session.image_path)
        
        return WAITING_FOR_IMAGE
        
    except Exception as e:
        logger.error(f"Error finishing edit: {e}")
        await update.callback_query.edit_message_text(f"❌ Lỗi khi lưu ảnh: {str(e)}")
        return EDITING_MODE


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel operation"""
    await update.message.reply_text("❌ Đã hủy bỏ. Gửi /start để bắt đầu lại.")
    return WAITING_FOR_IMAGE


def main():
    """Start the bot"""
    # Create application
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Create conversation handler
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start)],
        states={
            WAITING_FOR_IMAGE: [MessageHandler(filters.PHOTO, handle_image)],
            EDITING_MODE: [
                CallbackQueryHandler(button_callback),
                MessageHandler(filters.PHOTO, handle_watermark_image),
            ],
            AWAITING_EDIT_PARAMS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, handle_edit_params),
                MessageHandler(filters.PHOTO, handle_watermark_image),
            ]
        },
        fallbacks=[CommandHandler('cancel', cancel), CommandHandler('start', start)],
    )
    
    # Add handlers
    application.add_handler(conv_handler)
    application.add_handler(CommandHandler('start', start))
    
    # Start the bot
    logger.info("🤖 Bot đang chạy...")
    application.run_polling()


if __name__ == '__main__':
    main()

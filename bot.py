from telegram import Update, ChatPermissions
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from datetime import timedelta

TOKEN = "8455396446:AAFYQhIixRaY8L8xR-V7Bn9i7ss39-GDQ-E"

# Sadece admin kontrolü
async def is_admin(update: Update):
    member = await update.effective_chat.get_member(update.message.from_user.id)
    return member.status in ["administrator", "creator"]


# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Merhaba! Yönetim botu aktif 🚀")


# ADMIN TAG - tüm yöneticileri etiketler
async def admintag(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update):
        return await update.message.reply_text("Bu komutu sadece adminler kullanabilir!")

    admins = await update.effective_chat.get_administrators()
    text = "👮‍♂️ *Adminler:*\n"
    for admin in admins:
        user = admin.user
        text += f"- [{user.first_name}](tg://user?id={user.id})\n"

    await update.message.reply_text(text, parse_mode="Markdown")


# BAN
async def ban(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update):
        return await update.message.reply_text("Bu komutu sadece adminler kullanabilir!")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Ban için bir mesajı cevaplayın!")

    user_id = update.message.reply_to_message.from_user.id
    await update.effective_chat.ban_member(user_id)
    await update.message.reply_text("❌ Kullanıcı banlandı.")


# KICK
async def kick(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update):
        return await update.message.reply_text("Bu komutu sadece adminler kullanabilir!")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Kick için mesajı cevaplayın!")

    user_id = update.message.reply_to_message.from_user.id
    await update.effective_chat.ban_member(user_id)
    await update.effective_chat.unban_member(user_id)
    await update.message.reply_text("👢 Kullanıcı kicklendi.")


# MUTE
async def mute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update):
        return await update.message.reply_text("Bu komutu sadece adminler kullanabilir!")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Mute için mesajı cevaplayın!")

    try:
        dakika = int(context.args[0])
    except:
        return await update.message.reply_text("Kullanım: /mute 10")

    user_id = update.message.reply_to_message.from_user.id
    permissions = ChatPermissions(can_send_messages=False)

    await update.effective_chat.restrict_member(
        user_id,
        permissions,
        until_date=update.message.date + timedelta(minutes=dakika),
    )

    await update.message.reply_text(f"🤐 Kullanıcı {dakika} dakika mute edildi.")


# UNMUTE
async def unmute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update):
        return await update.message.reply_text("Bu komutu sadece adminler kullanabilir!")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Unmute için mesajı cevaplayın!")

    user_id = update.message.reply_to_message.from_user.id
    permissions = ChatPermissions(can_send_messages=True)

    await update.effective_chat.restrict_member(user_id, permissions)
    await update.message.reply_text("🔊 Kullanıcının sesi açıldı.")


# ADMIN YAPMA
async def promote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update):
        return await update.message.reply_text("Bu komutu sadece adminler kullanabilir!")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Admin yapmak için mesajı cevaplayın!")

    user_id = update.message.reply_to_message.from_user.id

    await update.effective_chat.promote_member(
        user_id,
        can_change_info=True,
        can_delete_messages=True,
        can_invite_users=True,
        can_restrict_members=True,
        can_pin_messages=True,
        can_promote_members=False
    )

    await update.message.reply_text("⚡ Kullanıcı admin yapıldı!")


# ADMIN ALMA
async def demote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_admin(update):
        return await update.message.reply_text("Bu komutu sadece adminler kullanabilir!")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Admin almak için mesajı cevaplayın!")

    user_id = update.message.reply_to_message.from_user.id

    await update.effective_chat.promote_member(
        user_id,
        can_change_info=False,
        can_delete_messages=False,
        can_invite_users=False,
        can_restrict_members=False,
        can_pin_messages=False,
        can_promote_members=False
    )

    await update.message.reply_text("⚠️ Kullanıcıdan admin yetkileri alındı.")


# BOTU BAŞLAT
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("admintag", admintag))
app.add_handler(CommandHandler("ban", ban))
app.add_handler(CommandHandler("kick", kick))
app.add_handler(CommandHandler("mute", mute))
app.add_handler(CommandHandler("unmute", unmute))
app.add_handler(CommandHandler("promote", promote))
app.add_handler(CommandHandler("demote", demote))

app.run_polling()

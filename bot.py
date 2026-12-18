import discord

# التوكن
TOKEN = "MTU0NzY1NjA3NjExODMzNTU0MA.GWGniS.u_G1ry_s4g0lLZ9844TcLI_mcwsjQQTRb8tvQc"

# آيدي الروم
CHANNEL_ID = 1580917183347826751

intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"✅ تم تشغيل البوت: {bot.user}")
    print(f"📺 الروم المطلوب: {CHANNEL_ID}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    # سطر التشخيص: يعرض كل رسالة توصل للبوت
    print(f"💬 رسالة من {message.author} | روم {message.channel.id} | المحتوى: {message.content}")
    if message.channel.id != CHANNEL_ID:
        return
    if "السلام عليكم" in message.content:
        await message.reply(f"وعليكم السلام ورحمة الله وبركاته {message.author.mention} 👋")
        print("✅ تم الرد!")

bot.run(TOKEN)

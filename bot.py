import discord
import random
from discord.ext import commands
from flask import Flask
from threading import Thread
import os

app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    # Render 會自動分配 PORT 變數，若無則預設 8080
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run_flask)
    t.start()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

replies = [

    "恐怕誰也不會相信吧，在那個第一次看見那個人的瞬間，說出與王城大廳內所有人為敵的大話、那番大放厥詞的當事人，也無法完全掩飾，這是出自浮躁情緒與舉動的發言。對此……對此，僅有一名——深受感動的男人存在",
   "おそらく誰も信じたりしないだろう,あの瞬間,王城の大広間にいた全員を敵に回した大法螺吹き,言い切った当人さえもどこか浮ついた感情と勢い任せであることを隠し切れずにいた発言,それにただ一人感銘を受けた男がいたことなど",
   "雖然不知道咖哩烏冬是甚麼，但我會注意的。",
   "但我並非名為尤里烏斯的人，對了...就叫我尤里吧，只是一個流浪的傭兵。",
   "我終有一天...會受到懲罰吧。",
   "用你的眼睛，由我來斬。——吾友，菜月昴。",
   "我好想再跟你多聊聊阿...菜月昴，我好想叫你一聲，朋友。",
   "昴...對於我的事，你還...",
   "被忘記...還是忘記，哪個比較痛苦呢?",
   "你放心吧，現在毫無疑問，你是除了我之外最了解我的人。",
   "我是『最優的騎士』，尤里烏斯・尤克歷烏斯。",
   "先說清楚，我當時可是放了很多水。",
   "我的介紹只能交給你了。",

]

@bot.event
async def on_ready():
    print(f"登入：{bot.user}")
    await bot.change_presence(activity=discord.Game(name="申請補發身分證"))
    

if __name__ == "__main__":
    keep_alive()  # 先啟動網頁伺服器
    # 從環境變數讀取 Token，避免將密鑰公開在程式碼中
    token = os.environ.get("DISCORD_TOKEN")

@bot.event
async def on_message(message):

    if message.author.bot:
        return

    text = message.content.lower()

    if "菜月昴" in message.content:
        await message.channel.send(random.choice(replies))
    elif "486" in text:
        await message.channel.send(random.choice(replies))
   
    await bot.process_commands(message)

bot.run(token)

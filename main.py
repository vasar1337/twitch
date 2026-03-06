import random
import datetime
from twitchio.ext import commands

# ======================
# Конфигурация
# ======================

TWITCH_TOKEN = "oauth:figtg8v8v6luvg6b71r6t3dxgdp0lg"
BOT_NICK = "vasar_bot"
TWITCH_CHANNEL = "wetwafer7"

TELEGRAM_LINK = "https://t.me/wetwafer"
DONATE_LINK = "https://www.donationalerts.com/r/wetwafwr7"

stream_start = None
watch_time = {}
chat_users = set()


# ======================
# Бот
# ======================

class Bot(commands.Bot):

    def __init__(self):
        super().__init__(
            token=TWITCH_TOKEN,
            prefix="!",
            initial_channels=[TWITCH_CHANNEL]
        )

    async def event_ready(self):
        print(f"Бот {BOT_NICK} запущен")

    async def event_message(self, message):

        global stream_start

        if message.echo:
            return

        user = message.author.name.lower()
        chat_users.add(user)

        # проверяем идет ли стрим
        streams = await self.fetch_streams(user_logins=[TWITCH_CHANNEL])

        if streams:
            if stream_start is None:
                stream_start = datetime.datetime.now()

            if user not in watch_time:
                watch_time[user] = datetime.datetime.now()

        await self.handle_commands(message)

    # ======================
    # INFO
    # ======================

    @commands.command()
    async def info(self, ctx):
        await ctx.send("я твич бот разработанный @vasar1337 для канала @wetwafer7 <3")

    # ======================
    # TELEGRAM
    # ======================

    @commands.command()
    async def tg(self, ctx):

        args = ctx.message.content.split()

        if len(args) == 1:
            await ctx.send(f"лучший телеграм канал → {TELEGRAM_LINK}")
            return

        if len(args) == 2:

            if not ctx.author.is_mod and ctx.author.name.lower() != TWITCH_CHANNEL:
                return

            try:
                count = int(args[1])
            except:
                return

            count = max(1, min(count, 10))

            for _ in range(count):
                await ctx.send(f"лучший телеграм канал → {TELEGRAM_LINK}")

    # ======================
    # DONATE
    # ======================

    @commands.command()
    async def donate(self, ctx):

        args = ctx.message.content.split()

        if len(args) == 1:
            await ctx.send(f"поддержать → {DONATE_LINK}")
            return

        if len(args) == 2:

            if not ctx.author.is_mod and ctx.author.name.lower() != TWITCH_CHANNEL:
                return

            try:
                count = int(args[1])
            except:
                return

            count = max(1, min(count, 10))

            for _ in range(count):
                await ctx.send(f"поддержать → {DONATE_LINK}")

    # ======================
    # СНЕЖОК
    # ======================

    @commands.command(name="снежок")
    async def snow(self, ctx):

        if len(chat_users) < 2:
            await ctx.send("в чате мало людей")
            return

        target = random.choice(list(chat_users))

        actions = [
            "попал",
            "промазал",
            "попал в голову",
            "в ногу",
            "в попу", 
            "в яйца",
            "промеж лопаток "
        ]

        action = random.choice(actions)

        await ctx.send(f"{ctx.author.name} {action} @{target}")

    # ======================
    # MOD USERS
    # ======================

    @commands.command()
    async def moduser(self, ctx):

        mods = [user for user in chat_users]

        if len(mods) == 0:
            await ctx.send("модераторов нет")
        else:
            await ctx.send("Модераторы: " + ", ".join(mods))

    # ======================
    # VIP USERS
    # ======================

    @commands.command()
    async def vipuser(self, ctx):
        await ctx.send("Активных VIP нет")

    # ======================
    # TIME
    # ======================

    @commands.command()
    async def time(self, ctx):

        global stream_start

        streams = await self.fetch_streams(user_logins=[TWITCH_CHANNEL])

        if not streams:
            await ctx.send("стрим сейчас не идет")
            return

        now = datetime.datetime.now()

        stream_time = now - stream_start

        user = ctx.author.name.lower()

        if user in watch_time:
            watch = now - watch_time[user]
        else:
            watch = datetime.timedelta()

        await ctx.send(
            f"Стрим идет {str(stream_time).split('.')[0]} | "
            f"{ctx.author.name} смотрит {str(watch).split('.')[0]}"
        )


# ======================
# Запуск
# ======================

bot = Bot()
bot.run()
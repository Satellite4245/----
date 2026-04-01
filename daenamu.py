import aiosqlite
from discord import app_commands
import discord
from discord.ext import commands
import sys
import os
import dotenv

dotenv.load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='-=-', intents=intents, status=discord.Status.idle)

allowed = [821237475979952208]

def is_allowed():
    async def predicate(ctx):
        return ctx.author.id in allowed
    return commands.check(predicate)

@bot.event
async def on_ready():
    print('- 다음으로 로그인되었습니다.', bot.user.name, bot.user.id, sep='\n -')
    
@bot.hybrid_command(name='test', aliases=['테스트'], description="봇의 상태를 테스트합니다.")
@commands.has_permissions(administrator=True)
async def testing(ctx):
    await ctx.send(f'{ctx.author.mention}님. 봇이 정상적으로 동작하고 있습니다.')

@bot.command(name='sync')
@is_allowed()
async def sync(ctx):
    msg = await ctx.send("🔄 슬래시 명령어를 동기화 중입니다...")
    try:
        synced = await bot.tree.sync()
        await msg.edit(content=f"✅ {len(synced)}개의 슬래시 명령어가 동기화되었습니다.")
    except Exception as e:
        await msg.edit(content=f"❌ 동기화 중 오류 발생: {e}")

@bot.tree.command(name='대나무숲',description='대나무숲에 몰래 글을 남깁니다.')
@app_commands.describe(content = '메시지 내용')
async def daenamu(interaction: discord.Interaction, content : str):
    c = bot.get_channel(1488446182639276092)
    await interaction.response.send_message(f'[{content}]를 전송했습니다.', ephemeral=True)
    await c.send(content)

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        embed = discord.Embed(
            title = '❌ 거부됨',
            description=f'해당 명령어를 이용할 권한이 없습니다.',
            color = discord.Color.brand_red()
        )
        await ctx.send(embed=embed);
    elif isinstance(error, commands.CommandNotFound):
        print('앙')
    elif isinstance(error, commands.ExtensionAlreadyLoaded):
        print('Heee Ha!')
    elif isinstance(error, commands.MissingRequiredArgument):
        embed = discord.Embed(
            title = '⚠️ 오류',
            description=f'명령어가 요구하는 필수 인자값이 누락되었습니다.\n명령어를 확인하고, 다시 입력해주십시오.',
            color = discord.Color.brand_red()
        )
        await ctx.send(embed=embed)
    else:
        print(f'Errors! : {error}')

token = os.getenv('BOT_TOKEN')

bot.run(token)
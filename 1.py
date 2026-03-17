# Discord Bot Code

import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.bans = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Example global ban command
@bot.command()
@commands.has_permissions(ban_members=True)
async def global_ban(ctx, user: discord.User):
    for guild in bot.guilds:
        await guild.ban(user)
    await ctx.send(f'{user} has been globally banned from all servers!')

# Example cooldown command
@bot.command()
@commands.has_permissions(ban_members=True)
@commands.cooldown(1, 60, commands.BucketType.guild)
async def temp_ban(ctx, user: discord.User, duration: int):
    await ctx.guild.ban(user)
    await ctx.send(f'{user} has been banned for {duration} seconds!')
    await asyncio.sleep(duration)
    await ctx.guild.unban(user)
    await ctx.send(f'{user} has been unbanned after {duration} seconds!')

bot.run('YOUR_BOT_TOKEN')
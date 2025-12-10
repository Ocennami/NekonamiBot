import discord
from discord.ext import commands
from discord import app_commands
import random
import aiohttp
from typing import Optional
from i18n import i18n

class Fun(commands.Cog):
    """🎮 Lệnh giải trí và mini game"""
    
    def __init__(self, bot):
        self.bot = bot
        
    # 8ball
    @app_commands.command(name="8ball", description="Hỏi quả cầu may mắn")
    @app_commands.describe(question="Câu hỏi của bạn")
    async def eightball(self, interaction: discord.Interaction, question: str):
        guild_id = interaction.guild.id
        responses = i18n.get('fun.8ball_responses', guild_id)
        
        embed = discord.Embed(
            title=i18n.get('fun.8ball_title', guild_id),
            color=discord.Color.purple()
        )
        embed.add_field(name=i18n.get('fun.8ball_question', guild_id), value=question, inline=False)
        embed.add_field(name=i18n.get('fun.8ball_answer', guild_id), value=random.choice(responses), inline=False)
        
        await interaction.response.send_message(embed=embed)
        
    # Coinflip
    @app_commands.command(name="coinflip", description="Tung đồng xu")
    async def coinflip(self, interaction: discord.Interaction):
        guild_id = interaction.guild.id
        heads = i18n.get('fun.coinflip_heads', guild_id)
        tails = i18n.get('fun.coinflip_tails', guild_id)
        result = random.choice([heads, tails])
        
        embed = discord.Embed(
            title=i18n.get('fun.coinflip_title', guild_id),
            description=i18n.get('fun.coinflip_result', guild_id, result=result),
            color=discord.Color.gold()
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Dice roll
    @app_commands.command(name="dice", description="Tung xúc xắc")
    @app_commands.describe(sides="Số mặt của xúc xắc (mặc định: 6)")
    async def dice(self, interaction: discord.Interaction, sides: Optional[int] = 6):
        guild_id = interaction.guild.id
        if sides < 2:
            return await interaction.response.send_message(
                i18n.get('errors.dice_min_sides', guild_id), 
                ephemeral=True
            )
        
        result = random.randint(1, sides)
        
        embed = discord.Embed(
            title=i18n.get('fun.dice_title', guild_id),
            description=i18n.get('fun.dice_result', guild_id, sides=sides, result=result),
            color=discord.Color.blue()
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Random number
    @app_commands.command(name="random", description="Số ngẫu nhiên")
    @app_commands.describe(min_num="Số nhỏ nhất", max_num="Số lớn nhất")
    async def random_number(self, interaction: discord.Interaction, min_num: int = 1, max_num: int = 100):
        guild_id = interaction.guild.id
        if min_num >= max_num:
            return await interaction.response.send_message(
                i18n.get('errors.min_greater_max', guild_id), 
                ephemeral=True
            )
        
        result = random.randint(min_num, max_num)
        
        embed = discord.Embed(
            title=i18n.get('fun.random_title', guild_id),
            description=i18n.get('fun.random_result', guild_id, min=min_num, max=max_num, result=result),
            color=discord.Color.random()
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Choose
    @app_commands.command(name="choose", description="Chọn ngẫu nhiên từ danh sách")
    @app_commands.describe(choices="Các lựa chọn (cách nhau bởi dấu ,)")
    async def choose(self, interaction: discord.Interaction, choices: str):
        guild_id = interaction.guild.id
        options = [choice.strip() for choice in choices.split(",")]
        
        if len(options) < 2:
            return await interaction.response.send_message(
                i18n.get('errors.min_choices', guild_id), 
                ephemeral=True
            )
        
        result = random.choice(options)
        
        embed = discord.Embed(
            title=i18n.get('fun.choose_title', guild_id),
            color=discord.Color.green()
        )
        embed.add_field(name=i18n.get('fun.choose_options', guild_id), value=", ".join(options), inline=False)
        embed.add_field(name=i18n.get('fun.choose_result', guild_id), value=f"**{result}**", inline=False)
        
        await interaction.response.send_message(embed=embed)
        
    # Meme
    @app_commands.command(name="meme", description="Ảnh meme ngẫu nhiên")
    async def meme(self, interaction: discord.Interaction):
        guild_id = interaction.guild.id
        await interaction.response.defer()
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get("https://meme-api.com/gimme") as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        
                        embed = discord.Embed(
                            title=data.get("title", "Meme"),
                            color=discord.Color.random()
                        )
                        embed.set_image(url=data["url"])
                        embed.set_footer(text=i18n.get('fun.meme_upvotes', guild_id, count=data.get('ups', 0)) + f" • r/{data.get('subreddit', 'memes')}")
                        
                        await interaction.followup.send(embed=embed)
                    else:
                        await interaction.followup.send(i18n.get('errors.meme_failed', guild_id))
        except Exception as e:
            await interaction.followup.send(i18n.get('errors.generic_error', guild_id, error=str(e)))
            
    # Joke
    @app_commands.command(name="joke", description="Câu đùa ngẫu nhiên")
    async def joke(self, interaction: discord.Interaction):
        guild_id = interaction.guild.id
        jokes = i18n.get('fun.jokes', guild_id)
        
        embed = discord.Embed(
            title=i18n.get('fun.joke_title', guild_id),
            description=random.choice(jokes),
            color=discord.Color.gold()
        )
        
        await interaction.response.send_message(embed=embed)
        
    # RPS (Rock Paper Scissors)
    @app_commands.command(name="rps", description="Kéo búa bao với bot")
    @app_commands.describe(choice="Lựa chọn của bạn")
    @app_commands.choices(choice=[
        app_commands.Choice(name="🪨 Búa", value="rock"),
        app_commands.Choice(name="📄 Bao", value="paper"),
        app_commands.Choice(name="✂️ Kéo", value="scissors")
    ])
    async def rps(self, interaction: discord.Interaction, choice: app_commands.Choice[str]):
        guild_id = interaction.guild.id
        choices = {
            "rock": i18n.get('fun.rps_rock', guild_id),
            "paper": i18n.get('fun.rps_paper', guild_id),
            "scissors": i18n.get('fun.rps_scissors', guild_id)
        }
        
        bot_choice = random.choice(list(choices.keys()))
        user_choice = choice.value
        
        # Determine winner
        if user_choice == bot_choice:
            result = i18n.get('fun.rps_tie', guild_id)
            color = discord.Color.yellow()
        elif (user_choice == "rock" and bot_choice == "scissors") or \
             (user_choice == "paper" and bot_choice == "rock") or \
             (user_choice == "scissors" and bot_choice == "paper"):
            result = i18n.get('fun.rps_win', guild_id)
            color = discord.Color.green()
        else:
            result = i18n.get('fun.rps_lose', guild_id)
            color = discord.Color.red()
        
        embed = discord.Embed(
            title=i18n.get('fun.rps_title', guild_id),
            color=color
        )
        embed.add_field(name=i18n.get('fun.rps_you_chose', guild_id), value=choices[user_choice], inline=True)
        embed.add_field(name=i18n.get('fun.rps_bot_chose', guild_id), value=choices[bot_choice], inline=True)
        embed.add_field(name=i18n.get('fun.rps_result', guild_id), value=result, inline=False)
        
        await interaction.response.send_message(embed=embed)
        
    # Say (bot repeats message)
    @app_commands.command(name="say", description="Bot nói lại tin nhắn của bạn")
    @app_commands.describe(message="Tin nhắn cần nói")
    async def say(self, interaction: discord.Interaction, message: str):
        guild_id = interaction.guild.id
        await interaction.response.send_message(i18n.get('fun.say_success', guild_id), ephemeral=True)
        await interaction.channel.send(message)
        
    # Embed creator
    @app_commands.command(name="embed", description="Tạo embed đẹp")
    @app_commands.describe(title="Tiêu đề", description="Nội dung", color="Màu (hex)")
    async def embed_create(self, interaction: discord.Interaction, title: str, description: str, color: Optional[str] = None):
        guild_id = interaction.guild.id
        embed_color = discord.Color.blue()
        
        if color:
            try:
                embed_color = discord.Color(int(color.replace("#", ""), 16))
            except:
                pass
        
        embed = discord.Embed(
            title=title,
            description=description,
            color=embed_color,
            timestamp=interaction.created_at
        )
        embed.set_footer(
            text=i18n.get('fun.embed_footer', guild_id, user=interaction.user.name), 
            icon_url=interaction.user.display_avatar.url
        )
        
        await interaction.response.send_message(i18n.get('fun.embed_success', guild_id), ephemeral=True)
        await interaction.channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Fun(bot))


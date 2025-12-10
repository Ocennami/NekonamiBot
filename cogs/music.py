import discord
from discord.ext import commands
from discord import app_commands
import asyncio
from typing import Optional
import os
from i18n import i18n

try:
    import yt_dlp as youtube_dl  # type: ignore
    HAS_YTDLP = True
    # Suppress noise about console usage from errors
    youtube_dl.utils.bug_reports_message = lambda: ''
except ImportError:
    HAS_YTDLP = False
    youtube_dl = None

ytdl_format_options = {
    'format': 'bestaudio/best',
    'outtmpl': '%(extractor)s-%(id)s-%(title)s.%(ext)s',
    'restrictfilenames': True,
    'noplaylist': True,
    'nocheckcertificate': True,
    'ignoreerrors': False,
    'logtostderr': False,
    'quiet': True,
    'no_warnings': True,
    'default_search': 'auto',
    'source_address': '0.0.0.0',
    'extract_flat': False
}

ffmpeg_options = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}

if HAS_YTDLP:
    ytdl = youtube_dl.YoutubeDL(ytdl_format_options)
else:
    ytdl = None

class YTDLSource(discord.PCMVolumeTransformer):
    def __init__(self, source, *, data, volume=0.5):
        super().__init__(source, volume)
        self.data = data
        self.title = data.get('title')
        self.url = data.get('url')
        self.duration = data.get('duration', 0)
        self.thumbnail = data.get('thumbnail')
        self.uploader = data.get('uploader')

    @classmethod
    async def from_url(cls, url, *, loop=None, stream=True):
        loop = loop or asyncio.get_event_loop()
        data = await loop.run_in_executor(None, lambda: ytdl.extract_info(url, download=not stream))

        if 'entries' in data:
            data = data['entries'][0]

        filename = data['url'] if stream else ytdl.prepare_filename(data)
        return cls(discord.FFmpegPCMAudio(filename, **ffmpeg_options), data=data)

class MusicQueue:
    """Quản lý hàng đợi nhạc"""
    def __init__(self):
        self.queue = []
        self.current = None
        self.loop = False
        self.loop_queue = False
        
    def add(self, song):
        self.queue.append(song)
        
    def get_next(self):
        if self.loop and self.current:
            return self.current
        if self.queue:
            self.current = self.queue.pop(0)
            if self.loop_queue:
                self.queue.append(self.current)
            return self.current
        return None
        
    def clear(self):
        self.queue.clear()
        self.current = None
        
    def shuffle(self):
        import random
        random.shuffle(self.queue)

class Music(commands.Cog):
    """🎵 Phát nhạc từ YouTube"""
    
    def __init__(self, bot):
        self.bot = bot
        self.queues = {}  # guild_id: MusicQueue
        
    def get_queue(self, guild_id):
        """Lấy queue của server"""
        if guild_id not in self.queues:
            self.queues[guild_id] = MusicQueue()
        return self.queues[guild_id]
        
    @app_commands.command(name="play", description="Phát nhạc từ YouTube")
    @app_commands.describe(query="Tên bài hát hoặc URL YouTube")
    async def play(self, interaction: discord.Interaction, query: str):
        """Phát nhạc"""
        guild_id = interaction.guild.id
        
        if not HAS_YTDLP:
            return await interaction.response.send_message(
                i18n.get('errors.music_unavailable', guild_id), 
                ephemeral=True
            )
        
        if not interaction.user.voice:
            return await interaction.response.send_message(
                i18n.get('errors.not_in_voice', guild_id), 
                ephemeral=True
            )
        
        await interaction.response.defer()
        
        # Join voice channel nếu chưa join
        if not interaction.guild.voice_client:
            await interaction.user.voice.channel.connect()
        elif interaction.guild.voice_client.channel != interaction.user.voice.channel:
            await interaction.guild.voice_client.move_to(interaction.user.voice.channel)
        
        try:
            # Search/load song
            async with interaction.channel.typing():
                player = await YTDLSource.from_url(query, loop=self.bot.loop, stream=True)
                
            queue = self.get_queue(interaction.guild.id)
            
            # Nếu đang phát, thêm vào queue
            if interaction.guild.voice_client.is_playing():
                queue.add(player)
                
                embed = discord.Embed(
                    title=i18n.get('music.added_to_queue_title', guild_id),
                    description=f"**[{player.title}]({query})**",
                    color=discord.Color.green()
                )
                embed.add_field(name=i18n.get('music.position', guild_id), value=f"#{len(queue.queue)}", inline=True)
                if player.duration:
                    minutes, seconds = divmod(player.duration, 60)
                    embed.add_field(name=i18n.get('common.duration', guild_id), value=f"{int(minutes)}:{int(seconds):02d}", inline=True)
                if player.uploader:
                    embed.add_field(name=i18n.get('music.channel_label', guild_id), value=player.uploader, inline=True)
                if player.thumbnail:
                    embed.set_thumbnail(url=player.thumbnail)
                
                await interaction.followup.send(embed=embed)
            else:
                # Phát ngay
                queue.current = player
                interaction.guild.voice_client.play(
                    player,
                    after=lambda e: asyncio.run_coroutine_threadsafe(
                        self.play_next(interaction.guild),
                        self.bot.loop
                    )
                )
                
                embed = discord.Embed(
                    title=i18n.get('music.now_playing_title', guild_id),
                    description=f"**[{player.title}]({query})**",
                    color=discord.Color.blue()
                )
                if player.duration:
                    minutes, seconds = divmod(player.duration, 60)
                    embed.add_field(name=i18n.get('common.duration', guild_id), value=f"{int(minutes)}:{int(seconds):02d}", inline=True)
                if player.uploader:
                    embed.add_field(name=i18n.get('music.channel_label', guild_id), value=player.uploader, inline=True)
                if player.thumbnail:
                    embed.set_thumbnail(url=player.thumbnail)
                
                await interaction.followup.send(embed=embed)
                
        except Exception as e:
            await interaction.followup.send(i18n.get('errors.generic_error', guild_id, error=str(e)))
            
    async def play_next(self, guild):
        """Phát bài tiếp theo trong queue"""
        queue = self.get_queue(guild.id)
        next_song = queue.get_next()
        
        if next_song and guild.voice_client:
            guild.voice_client.play(
                next_song,
                after=lambda e: asyncio.run_coroutine_threadsafe(
                    self.play_next(guild),
                    self.bot.loop
                )
            )
            
    @app_commands.command(name="pause", description="Tạm dừng nhạc")
    async def pause(self, interaction: discord.Interaction):
        """Tạm dừng"""
        guild_id = interaction.guild.id
        if interaction.guild.voice_client and interaction.guild.voice_client.is_playing():
            interaction.guild.voice_client.pause()
            await interaction.response.send_message(i18n.get('music.paused', guild_id))
        else:
            await interaction.response.send_message(
                i18n.get('errors.no_music_playing', guild_id), 
                ephemeral=True
            )
            
    @app_commands.command(name="resume", description="Tiếp tục phát nhạc")
    async def resume(self, interaction: discord.Interaction):
        """Tiếp tục"""
        guild_id = interaction.guild.id
        if interaction.guild.voice_client and interaction.guild.voice_client.is_paused():
            interaction.guild.voice_client.resume()
            await interaction.response.send_message(i18n.get('music.resumed', guild_id))
        else:
            await interaction.response.send_message(
                i18n.get('errors.music_not_paused', guild_id), 
                ephemeral=True
            )
            
    @app_commands.command(name="skip", description="Bỏ qua bài hiện tại")
    async def skip(self, interaction: discord.Interaction):
        """Skip bài"""
        guild_id = interaction.guild.id
        if interaction.guild.voice_client and interaction.guild.voice_client.is_playing():
            interaction.guild.voice_client.stop()
            await interaction.response.send_message(i18n.get('music.skipped', guild_id))
        else:
            await interaction.response.send_message(
                i18n.get('errors.no_music_playing', guild_id), 
                ephemeral=True
            )
            
    @app_commands.command(name="stop", description="Dừng phát nhạc và xóa queue")
    async def stop(self, interaction: discord.Interaction):
        """Dừng hẳn"""
        guild_id = interaction.guild.id
        queue = self.get_queue(interaction.guild.id)
        queue.clear()
        
        if interaction.guild.voice_client:
            interaction.guild.voice_client.stop()
            await interaction.response.send_message(i18n.get('music.stopped', guild_id))
        else:
            await interaction.response.send_message(
                i18n.get('errors.bot_not_in_voice', guild_id), 
                ephemeral=True
            )
            
    @app_commands.command(name="disconnect", description="Ngắt kết nối khỏi voice channel")
    async def disconnect(self, interaction: discord.Interaction):
        """Disconnect"""
        guild_id = interaction.guild.id
        if interaction.guild.voice_client:
            queue = self.get_queue(interaction.guild.id)
            queue.clear()
            await interaction.guild.voice_client.disconnect()
            await interaction.response.send_message(i18n.get('music.disconnected', guild_id))
        else:
            await interaction.response.send_message(
                i18n.get('errors.bot_not_in_voice', guild_id), 
                ephemeral=True
            )
            
    @app_commands.command(name="queue", description="Xem hàng đợi nhạc")
    async def queue_command(self, interaction: discord.Interaction):
        """Xem queue"""
        guild_id = interaction.guild.id
        queue = self.get_queue(interaction.guild.id)
        
        if not queue.current and not queue.queue:
            return await interaction.response.send_message(
                i18n.get('errors.queue_empty', guild_id), 
                ephemeral=True
            )
        
        embed = discord.Embed(
            title=i18n.get('music.queue_title', guild_id),
            color=discord.Color.blue()
        )
        
        if queue.current:
            embed.add_field(
                name=i18n.get('music.queue_current', guild_id),
                value=f"**{queue.current.title}**",
                inline=False
            )
        
        if queue.queue:
            queue_text = ""
            for i, song in enumerate(queue.queue[:10], 1):
                queue_text += f"`{i}.` {song.title}\n"
            
            embed.add_field(
                name=i18n.get('music.queue_next', guild_id, count=len(queue.queue)),
                value=queue_text,
                inline=False
            )
            
            if len(queue.queue) > 10:
                embed.set_footer(text=i18n.get('music.queue_more', guild_id, count=len(queue.queue) - 10))
        
        # Status
        status_text = ""
        if queue.loop:
            status_text += i18n.get('music.loop_current', guild_id) + "\n"
        if queue.loop_queue:
            status_text += i18n.get('music.loop_queue', guild_id) + "\n"
        
        if status_text:
            embed.add_field(name=i18n.get('music.queue_status', guild_id), value=status_text, inline=False)
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="nowplaying", description="Xem bài đang phát")
    async def nowplaying(self, interaction: discord.Interaction):
        """Now playing"""
        guild_id = interaction.guild.id
        queue = self.get_queue(interaction.guild.id)
        
        if not queue.current:
            return await interaction.response.send_message(
                i18n.get('errors.no_music_playing', guild_id), 
                ephemeral=True
            )
        
        embed = discord.Embed(
            title=i18n.get('music.now_playing_title', guild_id),
            description=f"**{queue.current.title}**",
            color=discord.Color.blue()
        )
        
        if queue.current.duration:
            minutes, seconds = divmod(queue.current.duration, 60)
            embed.add_field(name=i18n.get('common.duration', guild_id), value=f"{int(minutes)}:{int(seconds):02d}", inline=True)
        
        if queue.current.uploader:
            embed.add_field(name=i18n.get('music.channel_label', guild_id), value=queue.current.uploader, inline=True)
        
        if queue.current.thumbnail:
            embed.set_thumbnail(url=queue.current.thumbnail)
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="volume", description="Điều chỉnh âm lượng (0-100)")
    @app_commands.describe(volume="Âm lượng (0-100)")
    async def volume(self, interaction: discord.Interaction, volume: int):
        """Đặt volume"""
        guild_id = interaction.guild.id
        if not interaction.guild.voice_client:
            return await interaction.response.send_message(
                i18n.get('errors.bot_not_in_voice', guild_id), 
                ephemeral=True
            )
        
        if volume < 0 or volume > 100:
            return await interaction.response.send_message(
                i18n.get('errors.volume_range', guild_id), 
                ephemeral=True
            )
        
        interaction.guild.voice_client.source.volume = volume / 100
        await interaction.response.send_message(i18n.get('music.volume_set', guild_id, volume=volume))
        
    @app_commands.command(name="loop", description="Bật/tắt loop bài hiện tại")
    async def loop(self, interaction: discord.Interaction):
        """Loop bài hiện tại"""
        guild_id = interaction.guild.id
        queue = self.get_queue(interaction.guild.id)
        queue.loop = not queue.loop
        
        if queue.loop:
            await interaction.response.send_message(i18n.get('music.loop_on', guild_id))
        else:
            await interaction.response.send_message(i18n.get('music.loop_off', guild_id))
            
    @app_commands.command(name="loopqueue", description="Bật/tắt loop toàn bộ queue")
    async def loopqueue(self, interaction: discord.Interaction):
        """Loop queue"""
        guild_id = interaction.guild.id
        queue = self.get_queue(interaction.guild.id)
        queue.loop_queue = not queue.loop_queue
        
        if queue.loop_queue:
            await interaction.response.send_message(i18n.get('music.loop_queue_on', guild_id))
        else:
            await interaction.response.send_message(i18n.get('music.loop_queue_off', guild_id))
            
    @app_commands.command(name="shuffle", description="Xáo trộn queue")
    async def shuffle(self, interaction: discord.Interaction):
        """Shuffle queue"""
        guild_id = interaction.guild.id
        queue = self.get_queue(interaction.guild.id)
        
        if not queue.queue:
            return await interaction.response.send_message(
                i18n.get('errors.queue_empty', guild_id), 
                ephemeral=True
            )
        
        queue.shuffle()
        await interaction.response.send_message(i18n.get('music.shuffled', guild_id))
        
    @app_commands.command(name="clearqueue", description="Xóa toàn bộ queue")
    async def clear_queue(self, interaction: discord.Interaction):
        """Xóa queue"""
        guild_id = interaction.guild.id
        queue = self.get_queue(interaction.guild.id)
        queue.queue.clear()
        
        await interaction.response.send_message(i18n.get('music.cleared', guild_id))

async def setup(bot):
    await bot.add_cog(Music(bot))


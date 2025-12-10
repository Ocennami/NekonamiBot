import discord
from discord.ext import commands
from discord import app_commands
import json
import os
from typing import Optional
from i18n import i18n

class Welcome(commands.Cog):
    """🎉 Hệ thống chào mừng thành viên mới"""
    
    def __init__(self, bot):
        self.bot = bot
        self.config_file = "welcome_config.json"
        self.config = self.load_config()
        
    def load_config(self):
        """Load cấu hình welcome"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
        
    def save_config(self):
        """Lưu cấu hình welcome"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=4, ensure_ascii=False)
            
    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Gửi tin nhắn chào mừng khi có thành viên mới"""
        guild_id = str(member.guild.id)
        
        if guild_id not in self.config:
            return
        
        config = self.config[guild_id]
        
        # Send welcome message
        if 'welcome_channel' in config and config.get('welcome_enabled', True):
            channel = member.guild.get_channel(int(config['welcome_channel']))
            if channel:
                # Get custom message or use default
                custom_message = config.get('welcome_message', '')
                
                # Build welcome message
                if custom_message:
                    welcome_text = custom_message.replace('{mention}', member.mention)
                    welcome_text = welcome_text.replace('{user}', member.name)
                    welcome_text = welcome_text.replace('{server}', member.guild.name)
                    welcome_text = welcome_text.replace('{count}', str(member.guild.member_count))
                else:
                    welcome_text = f"Chào mừng bạn đã đến với {member.guild.name} | {member.guild.name}! Chúc bạn sẽ có quãng thời gian vui vẻ cùng mọi người trong server nhé!"
                
                # Create embed with custom styling
                embed = discord.Embed(
                    description=welcome_text,
                    color=0x5865F2  # Discord blurple color
                )
                
                # Set user avatar
                embed.set_author(
                    name=f"{member.name}",
                    icon_url=member.display_avatar.url
                )
                
                # Add custom fields from configuration
                if 'welcome_fields' in config and config['welcome_fields']:
                    for field in config['welcome_fields']:
                        emoji_text = f" {field.get('emoji', '')}" if field.get('emoji') else ""
                        embed.add_field(
                            name="",
                            value=f"{field['text']} <#{field['channel_id']}>{emoji_text}",
                            inline=False
                        )
                
                # Add server name at bottom
                embed.add_field(
                    name="",
                    value=f"***{member.guild.name}***",
                    inline=False
                )
                
                # Set custom image if provided, otherwise use default
                if config.get('welcome_image'):
                    embed.set_image(url=config['welcome_image'])
                
                embed.set_footer(text=f"Thành viên thứ {member.guild.member_count}")
                
                # Get greeting text (outside embed)
                greeting_text = config.get('greeting_text', '')
                if greeting_text:
                    greeting_text = greeting_text.replace('{mention}', member.mention)
                    greeting_text = greeting_text.replace('{user}', member.name)
                    greeting_text = greeting_text.replace('{server}', member.guild.name)
                    greeting_text = greeting_text.replace('{count}', str(member.guild.member_count))
                    await channel.send(content=greeting_text, embed=embed)
                else:
                    await channel.send(embed=embed)
        
        # Auto role
        if 'auto_role' in config:
            role = member.guild.get_role(int(config['auto_role']))
            if role:
                try:
                    await member.add_roles(role)
                except:
                    pass
                    
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        """Gửi tin nhắn tạm biệt khi thành viên rời đi"""
        guild_id = str(member.guild.id)
        
        if guild_id not in self.config:
            return
        
        config = self.config[guild_id]
        
        if 'goodbye_channel' in config and config.get('goodbye_enabled', True):
            channel = member.guild.get_channel(int(config['goodbye_channel']))
            if channel:
                message = config.get('goodbye_message', 'Tạm biệt **{user}**! 👋')
                message = message.replace('{mention}', member.mention)
                message = message.replace('{user}', member.name)
                message = message.replace('{server}', member.guild.name)
                message = message.replace('{count}', str(member.guild.member_count))
                
                embed = discord.Embed(
                    title="👋 Thành Viên Rời Đi",
                    description=message,
                    color=discord.Color.red()
                )
                embed.set_thumbnail(url=member.display_avatar.url)
                embed.set_footer(text=f"Còn lại {member.guild.member_count} thành viên")
                
                await channel.send(embed=embed)
                
    # Setup welcome channel
    @app_commands.command(name="setwelcome", description="Thiết lập kênh chào mừng")
    @app_commands.describe(channel="Kênh gửi tin nhắn chào mừng", message="Tin nhắn tùy chỉnh (dùng {mention}, {user}, {server}, {count})")
    @app_commands.checks.has_permissions(administrator=True)
    async def setwelcome(self, interaction: discord.Interaction, channel: discord.TextChannel, message: Optional[str] = None):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        self.config[guild_id]['welcome_channel'] = channel.id
        self.config[guild_id]['welcome_enabled'] = True
        
        if message:
            self.config[guild_id]['welcome_message'] = message
        
        self.save_config()
        
        embed = discord.Embed(
            title="✅ Đã Thiết Lập Welcome",
            color=discord.Color.green(),
            description=f"**Kênh:** {channel.mention}\n**Tin nhắn:** {message or 'Mặc định'}"
        )
        
        await interaction.response.send_message(embed=embed)
    
    # Set greeting text (outside embed)
    @app_commands.command(name="setgreeting", description="Thiết lập dòng chào bên ngoài embed")
    @app_commands.describe(text="Dòng chào (dùng {mention}, {user}, {server}, {count})")
    @app_commands.checks.has_permissions(administrator=True)
    async def setgreeting(self, interaction: discord.Interaction, text: str):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        self.config[guild_id]['greeting_text'] = text
        self.save_config()
        
        # Preview
        preview = text.replace('{mention}', interaction.user.mention)
        preview = preview.replace('{user}', interaction.user.name)
        preview = preview.replace('{server}', interaction.guild.name)
        preview = preview.replace('{count}', str(interaction.guild.member_count))
        
        embed = discord.Embed(
            title="✅ Đã Thiết Lập Dòng Chào",
            color=discord.Color.green(),
            description=f"**Preview:** {preview}"
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Setup goodbye channel
    @app_commands.command(name="setgoodbye", description="Thiết lập kênh tạm biệt")
    @app_commands.describe(channel="Kênh gửi tin nhắn tạm biệt", message="Tin nhắn tùy chỉnh (dùng {user}, {server}, {count})")
    @app_commands.checks.has_permissions(administrator=True)
    async def setgoodbye(self, interaction: discord.Interaction, channel: discord.TextChannel, message: Optional[str] = None):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        self.config[guild_id]['goodbye_channel'] = channel.id
        self.config[guild_id]['goodbye_enabled'] = True
        
        if message:
            self.config[guild_id]['goodbye_message'] = message
        
        self.save_config()
        
        embed = discord.Embed(
            title="✅ Đã Thiết Lập Goodbye",
            color=discord.Color.green(),
            description=f"**Kênh:** {channel.mention}\n**Tin nhắn:** {message or 'Mặc định'}"
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Setup auto role
    @app_commands.command(name="setautorole", description="Thiết lập vai trò tự động cho thành viên mới")
    @app_commands.describe(role="Vai trò sẽ được tự động thêm")
    @app_commands.checks.has_permissions(administrator=True)
    async def setautorole(self, interaction: discord.Interaction, role: discord.Role):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        self.config[guild_id]['auto_role'] = role.id
        self.save_config()
        
        embed = discord.Embed(
            title="✅ Đã Thiết Lập Auto Role",
            color=discord.Color.green(),
            description=f"Vai trò {role.mention} sẽ được tự động thêm cho thành viên mới!"
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Toggle welcome
    @app_commands.command(name="togglewelcome", description="Bật/tắt hệ thống welcome")
    @app_commands.checks.has_permissions(administrator=True)
    async def togglewelcome(self, interaction: discord.Interaction):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            return await interaction.response.send_message(i18n.get('errors.welcome_not_setup', interaction.guild.id), ephemeral=True)
        
        current = self.config[guild_id].get('welcome_enabled', True)
        self.config[guild_id]['welcome_enabled'] = not current
        self.save_config()
        
        status = "✅ Bật" if not current else "❌ Tắt"
        
        embed = discord.Embed(
            title=f"{status} Welcome",
            color=discord.Color.green() if not current else discord.Color.red()
        )
        
        await interaction.response.send_message(embed=embed)
        
    # Toggle goodbye
    @app_commands.command(name="togglegoodbye", description="Bật/tắt hệ thống goodbye")
    @app_commands.checks.has_permissions(administrator=True)
    async def togglegoodbye(self, interaction: discord.Interaction):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            return await interaction.response.send_message(i18n.get('errors.goodbye_not_setup', interaction.guild.id), ephemeral=True)
        
        current = self.config[guild_id].get('goodbye_enabled', True)
        self.config[guild_id]['goodbye_enabled'] = not current
        self.save_config()
        
        status = "✅ Bật" if not current else "❌ Tắt"
        
        embed = discord.Embed(
            title=f"{status} Goodbye",
            color=discord.Color.green() if not current else discord.Color.red()
        )
        
        await interaction.response.send_message(embed=embed)
    
    # Set welcome image
    @app_commands.command(name="setwelcomeimage", description="Thiết lập ảnh nền cho welcome message")
    @app_commands.describe(image_url="Link ảnh (URL)")
    @app_commands.checks.has_permissions(administrator=True)
    async def setwelcomeimage(self, interaction: discord.Interaction, image_url: str):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        self.config[guild_id]['welcome_image'] = image_url
        self.save_config()
        
        embed = discord.Embed(
            title="✅ Đã Thiết Lập Ảnh Welcome",
            color=discord.Color.green(),
            description="Ảnh nền đã được cập nhật!"
        )
        embed.set_image(url=image_url)
        
        await interaction.response.send_message(embed=embed)
    
    # Add a custom field to welcome message
    @app_commands.command(name="addwelcomefield", description="Thêm một dòng hướng dẫn vào welcome message")
    @app_commands.describe(
        text="Nội dung hiển thị (ví dụ: Đọc luật của Server tại kênh)",
        channel="Channel để mention",
        emoji="Emoji sau channel (tùy chọn, ví dụ: 🔥)"
    )
    @app_commands.checks.has_permissions(administrator=True)
    async def addwelcomefield(self, interaction: discord.Interaction, text: str, channel: discord.TextChannel, emoji: Optional[str] = None):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        # Initialize welcome_fields list if not exists
        if 'welcome_fields' not in self.config[guild_id]:
            self.config[guild_id]['welcome_fields'] = []
        
        # Add new field
        self.config[guild_id]['welcome_fields'].append({
            'text': text,
            'channel_id': channel.id,
            'emoji': emoji if emoji else ''
        })
        
        self.save_config()
        
        emoji_display = f" {emoji}" if emoji else ""
        embed = discord.Embed(
            title="✅ Đã Thêm Dòng Hướng Dẫn",
            color=discord.Color.green(),
            description=f"{text} {channel.mention}{emoji_display}"
        )
        
        await interaction.response.send_message(embed=embed)
    
    # Remove all welcome fields
    @app_commands.command(name="clearwelcomefields", description="Xóa tất cả dòng hướng dẫn trong welcome message")
    @app_commands.checks.has_permissions(administrator=True)
    async def clearwelcomefields(self, interaction: discord.Interaction):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        self.config[guild_id]['welcome_fields'] = []
        self.save_config()
        
        embed = discord.Embed(
            title="✅ Đã Xóa Tất Cả Dòng Hướng Dẫn",
            color=discord.Color.green()
        )
        
        await interaction.response.send_message(embed=embed)
    
    # List all welcome fields
    @app_commands.command(name="listwelcomefields", description="Xem danh sách các dòng hướng dẫn")
    @app_commands.checks.has_permissions(administrator=True)
    async def listwelcomefields(self, interaction: discord.Interaction):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config or not self.config[guild_id].get('welcome_fields'):
            return await interaction.response.send_message("❌ Chưa có dòng hướng dẫn nào!", ephemeral=True)
        
        fields = self.config[guild_id]['welcome_fields']
        description = ""
        
        for i, field in enumerate(fields, 1):
            channel = interaction.guild.get_channel(field['channel_id'])
            description += f"**{i}.** {field['text']} {channel.mention if channel else '(Channel đã bị xóa)'}\n"
        
        embed = discord.Embed(
            title="📋 Danh Sách Dòng Hướng Dẫn",
            color=discord.Color.blue(),
            description=description
        )
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Welcome(bot))

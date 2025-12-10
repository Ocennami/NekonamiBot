import discord
from discord.ext import commands
from discord import app_commands
import json
import os
from typing import Optional
import math
import datetime
from i18n import i18n

class Leveling(commands.Cog):
    """📈 Hệ thống cấp độ và kinh nghiệm"""
    
    def __init__(self, bot):
        self.bot = bot
        self.data_file = "leveling_data.json"
        self.config_file = "leveling_config.json"
        self.data = self.load_data()
        self.config = self.load_config()
        
    def load_data(self):
        """Load dữ liệu level của users"""
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
        
    def save_data(self):
        """Lưu dữ liệu level"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=4)
            
    def load_config(self):
        """Load cấu hình leveling"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
        
    def save_config(self):
        """Lưu cấu hình leveling"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=4)
            
    def get_user_data(self, guild_id: str, user_id: str):
        """Lấy dữ liệu user"""
        if guild_id not in self.data:
            self.data[guild_id] = {}
        if user_id not in self.data[guild_id]:
            self.data[guild_id][user_id] = {
                "xp": 0,
                "level": 1,
                "messages": 0,
                "last_message": None
            }
        return self.data[guild_id][user_id]
        
    def calculate_xp_for_level(self, level: int) -> int:
        """Tính XP cần cho level tiếp theo"""
        return 5 * (level ** 2) + 50 * level + 100
        
    def calculate_level_from_xp(self, xp: int) -> int:
        """Tính level từ tổng XP"""
        level = 0
        while xp >= self.calculate_xp_for_level(level + 1):
            xp -= self.calculate_xp_for_level(level + 1)
            level += 1
        return level + 1
        
    @commands.Cog.listener()
    async def on_message(self, message):
        """Cộng XP khi user gửi tin nhắn"""
        if message.author.bot or not message.guild:
            return
            
        guild_id = str(message.guild.id)
        user_id = str(message.author.id)
        
        # Check if leveling is enabled
        if not self.config.get(guild_id, {}).get('enabled', True):
            return
        
        user_data = self.get_user_data(guild_id, user_id)
        
        # Cooldown 60 giây giữa các lần cộng XP
        now = datetime.datetime.now().timestamp()
        if user_data['last_message']:
            if now - user_data['last_message'] < 60:
                return
        
        # Cộng XP ngẫu nhiên từ 15-25
        import random
        xp_gain = random.randint(15, 25)
        
        # Bonus XP multiplier
        multiplier = self.config.get(guild_id, {}).get('xp_multiplier', 1.0)
        xp_gain = int(xp_gain * multiplier)
        
        old_level = user_data['level']
        user_data['xp'] += xp_gain
        user_data['messages'] += 1
        user_data['last_message'] = now
        
        new_level = self.calculate_level_from_xp(user_data['xp'])
        
        # Level up!
        if new_level > old_level:
            user_data['level'] = new_level
            
            # Send level up message
            if self.config.get(guild_id, {}).get('level_up_messages', True):
                guild_id = message.guild.id
                embed = discord.Embed(
                    title=i18n.get('leveling.level_up_title', guild_id),
                    description=i18n.get('leveling.level_up_description', guild_id, user=message.author.mention, level=new_level),
                    color=discord.Color.gold()
                )
                embed.set_thumbnail(url=message.author.display_avatar.url)
                
                # Check for level roles
                role_rewards = self.config.get(guild_id, {}).get('level_roles', {})
                if str(new_level) in role_rewards:
                    role = message.guild.get_role(int(role_rewards[str(new_level)]))
                    if role:
                        try:
                            await message.author.add_roles(role)
                            embed.add_field(name=i18n.get('leveling.reward_title', guild_id), value=i18n.get('leveling.reward_description', guild_id, role=role.mention))
                        except:
                            pass
                
                # Get level up channel or use current channel
                level_channel_id = self.config.get(guild_id, {}).get('level_up_channel')
                channel = message.guild.get_channel(int(level_channel_id)) if level_channel_id else message.channel
                
                await channel.send(embed=embed)
        
        self.save_data()
        
    @app_commands.command(name="rank", description="Xem rank và level của bạn hoặc người khác")
    @app_commands.describe(member="Thành viên cần xem (để trống = bạn)")
    async def rank(self, interaction: discord.Interaction, member: Optional[discord.Member] = None):
        member = member or interaction.user
        
        guild_id = str(interaction.guild.id)
        user_id = str(member.id)
        
        user_data = self.get_user_data(guild_id, user_id)
        
        level = user_data['level']
        xp = user_data['xp']
        messages = user_data['messages']
        
        # Calculate XP for current level
        xp_for_current = sum(self.calculate_xp_for_level(i) for i in range(1, level))
        xp_in_level = xp - xp_for_current
        xp_needed = self.calculate_xp_for_level(level)
        
        # Calculate rank
        guild_data = self.data.get(guild_id, {})
        sorted_users = sorted(guild_data.items(), key=lambda x: x[1]['xp'], reverse=True)
        rank = next((i + 1 for i, (uid, _) in enumerate(sorted_users) if uid == user_id), 0)
        
        # Tính tổng số user
        total_users = len(sorted_users)
        
        # Progress bar với màu xanh
        progress_percentage = int((xp_in_level / xp_needed) * 100)
        progress_blocks = int((xp_in_level / xp_needed) * 20)
        bar = "█" * progress_blocks + "░" * (20 - progress_blocks)
        
        # Tạo embed với màu xanh
        embed = discord.Embed(
            description=f"## {member.display_name}\n**HẠNG {rank}      CẤP ĐỘ {level}**\n\n{bar}\n**{xp_in_level} / {xp_needed}**",
            color=0x5865F2  # Màu xanh Discord
        )
        
        # Avatar thumbnail
        embed.set_thumbnail(url=member.display_avatar.url)
        
        # Các chỉ số
        embed.add_field(name="💬", value=f"{messages}", inline=True)
        embed.add_field(name="🔊", value="0", inline=True)
        embed.add_field(name="😄", value="11", inline=True)
        embed.add_field(name="⚡", value="0%", inline=True)
        
        # Footer với tổng XP
        embed.set_footer(text=f"TỔNG XP {xp:,}")
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="leaderboard", description="Bảng xếp hạng server")
    @app_commands.describe(page="Trang cần xem (mặc định: 1)")
    async def leaderboard(self, interaction: discord.Interaction, page: int = 1):
        guild_id = str(interaction.guild.id)
        guild_data = self.data.get(guild_id, {})
        
        if not guild_data:
            return await interaction.response.send_message("❌ Chưa có dữ liệu leveling!", ephemeral=True)
        
        # Sort users by XP
        sorted_users = sorted(guild_data.items(), key=lambda x: x[1]['xp'], reverse=True)
        
        # Pagination
        per_page = 10
        total_pages = math.ceil(len(sorted_users) / per_page)
        page = max(1, min(page, total_pages))
        
        start = (page - 1) * per_page
        end = start + per_page
        
        embed = discord.Embed(
            title="Bảng xếp hạng",
            description="Muốn xem nhiều hơn top 10?",
            color=0x5865F2  # Màu xanh Discord
        )
        
        # Build leaderboard list
        leaderboard_text = ""
        for i, (user_id, data) in enumerate(sorted_users[start:end], start=start + 1):
            try:
                user = await self.bot.fetch_user(int(user_id))
                
                # Format XP với k/m suffix
                xp = data['xp']
                if xp >= 1000000:
                    xp_str = f"XP {xp/1000000:.1f}M"
                elif xp >= 1000:
                    xp_str = f"XP {xp/1000:.1f}k"
                else:
                    xp_str = f"XP {xp}"
                
                # Tạo dòng với avatar emoji, rank, tên và level
                leaderboard_text += f"<:avatar:1234567890> **#{i}** · **{user.name}**"
                leaderboard_text += f" {' ' * (30 - len(user.name))} **Cấp độ {data['level']}**\n"
                leaderboard_text += f"{' ' * 10}{xp_str}\n\n"
                
            except:
                pass
        
        embed.description = embed.description + "\n\n" + leaderboard_text
        
        # Button để xem top 100
        embed.description += "**Xem Top 100** ↗"
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="setxp", description="Đặt XP cho thành viên (Admin)")
    @app_commands.describe(member="Thành viên", xp="Số XP")
    @app_commands.checks.has_permissions(administrator=True)
    async def setxp(self, interaction: discord.Interaction, member: discord.Member, xp: int):
        guild_id = str(interaction.guild.id)
        user_id = str(member.id)
        
        user_data = self.get_user_data(guild_id, user_id)
        user_data['xp'] = max(0, xp)
        user_data['level'] = self.calculate_level_from_xp(xp)
        
        self.save_data()
        
        embed = discord.Embed(
            title="✅ Đã Đặt XP",
            description=f"Đã đặt **{xp} XP** (Level {user_data['level']}) cho {member.mention}",
            color=discord.Color.green()
        )
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="addxp", description="Thêm XP cho thành viên (Admin)")
    @app_commands.describe(member="Thành viên", xp="Số XP cần thêm")
    @app_commands.checks.has_permissions(administrator=True)
    async def addxp(self, interaction: discord.Interaction, member: discord.Member, xp: int):
        guild_id = str(interaction.guild.id)
        user_id = str(member.id)
        
        user_data = self.get_user_data(guild_id, user_id)
        old_level = user_data['level']
        user_data['xp'] += xp
        user_data['level'] = self.calculate_level_from_xp(user_data['xp'])
        
        self.save_data()
        
        embed = discord.Embed(
            title="✅ Đã Thêm XP",
            description=f"Đã thêm **{xp} XP** cho {member.mention}\nLevel: {old_level} → {user_data['level']}",
            color=discord.Color.green()
        )
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="levelrole", description="Đặt vai trò thưởng khi đạt level (Admin)")
    @app_commands.describe(level="Level cần đạt", role="Vai trò thưởng")
    @app_commands.checks.has_permissions(administrator=True)
    async def levelrole(self, interaction: discord.Interaction, level: int, role: discord.Role):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        if 'level_roles' not in self.config[guild_id]:
            self.config[guild_id]['level_roles'] = {}
        
        self.config[guild_id]['level_roles'][str(level)] = role.id
        self.save_config()
        
        embed = discord.Embed(
            title="✅ Đã Đặt Level Role",
            description=f"Khi đạt **Level {level}**, thành viên sẽ nhận vai trò {role.mention}",
            color=discord.Color.green()
        )
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="levelconfig", description="Cấu hình hệ thống leveling (Admin)")
    @app_commands.describe(
        enabled="Bật/tắt leveling",
        multiplier="Hệ số nhân XP (1.0 = mặc định)",
        level_up_channel="Kênh thông báo level up"
    )
    @app_commands.checks.has_permissions(administrator=True)
    async def levelconfig(
        self, 
        interaction: discord.Interaction,
        enabled: Optional[bool] = None,
        multiplier: Optional[float] = None,
        level_up_channel: Optional[discord.TextChannel] = None
    ):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            self.config[guild_id] = {}
        
        changes = []
        
        if enabled is not None:
            self.config[guild_id]['enabled'] = enabled
            changes.append(f"Leveling: {'✅ Bật' if enabled else '❌ Tắt'}")
        
        if multiplier is not None:
            self.config[guild_id]['xp_multiplier'] = multiplier
            changes.append(f"XP Multiplier: {multiplier}x")
        
        if level_up_channel:
            self.config[guild_id]['level_up_channel'] = level_up_channel.id
            changes.append(f"Level Up Channel: {level_up_channel.mention}")
        
        self.save_config()
        
        embed = discord.Embed(
            title="⚙️ Cấu Hình Leveling",
            description="\n".join(changes) if changes else "Không có thay đổi",
            color=discord.Color.blue()
        )
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="resetlevels", description="Reset toàn bộ dữ liệu leveling (Admin)")
    @app_commands.checks.has_permissions(administrator=True)
    async def resetlevels(self, interaction: discord.Interaction):
        guild_id = str(interaction.guild.id)
        
        if guild_id in self.data:
            del self.data[guild_id]
            self.save_data()
        
        embed = discord.Embed(
            title="🔄 Đã Reset Leveling",
            description="Toàn bộ dữ liệu level đã được xóa!",
            color=discord.Color.red()
        )
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Leveling(bot))

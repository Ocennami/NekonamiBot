import discord
from discord.ext import commands
from discord import app_commands
import json
import os
from typing import Optional
import datetime
from i18n import i18n

class Tickets(commands.Cog):
    """🎫 Hệ thống ticket hỗ trợ"""
    
    def __init__(self, bot):
        self.bot = bot
        self.config_file = "ticket_config.json"
        self.tickets_file = "tickets_data.json"
        self.config = self.load_config()
        self.tickets = self.load_tickets()
        
    def load_config(self):
        """Load cấu hình ticket"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
        
    def save_config(self):
        """Lưu cấu hình ticket"""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=4)
            
    def load_tickets(self):
        """Load dữ liệu tickets"""
        if os.path.exists(self.tickets_file):
            with open(self.tickets_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
        
    def save_tickets(self):
        """Lưu dữ liệu tickets"""
        with open(self.tickets_file, 'w', encoding='utf-8') as f:
            json.dump(self.tickets, f, indent=4)
            
    @app_commands.command(name="ticketsetup", description="Thiết lập hệ thống ticket (Admin)")
    @app_commands.describe(
        category="Category chứa ticket channels",
        support_role="Vai trò hỗ trợ ticket",
        log_channel="Kênh log ticket"
    )
    @app_commands.checks.has_permissions(administrator=True)
    async def ticketsetup(
        self,
        interaction: discord.Interaction,
        category: discord.CategoryChannel,
        support_role: Optional[discord.Role] = None,
        log_channel: Optional[discord.TextChannel] = None
    ):
        guild_id = str(interaction.guild.id)
        
        self.config[guild_id] = {
            'category_id': category.id,
            'support_role_id': support_role.id if support_role else None,
            'log_channel_id': log_channel.id if log_channel else None,
            'ticket_counter': 0
        }
        
        self.save_config()
        
        embed = discord.Embed(
            title="✅ Đã Thiết Lập Ticket System",
            color=discord.Color.green()
        )
        embed.add_field(name="📁 Category", value=category.mention, inline=False)
        if support_role:
            embed.add_field(name="👥 Support Role", value=support_role.mention, inline=False)
        if log_channel:
            embed.add_field(name="📝 Log Channel", value=log_channel.mention, inline=False)
        
        await interaction.response.send_message(embed=embed)
        
    @app_commands.command(name="ticketpanel", description="Tạo panel để user tạo ticket (Admin)")
    @app_commands.describe(channel="Kênh hiển thị panel")
    @app_commands.checks.has_permissions(administrator=True)
    async def ticketpanel(self, interaction: discord.Interaction, channel: discord.TextChannel):
        guild_id = str(interaction.guild.id)
        
        if guild_id not in self.config:
            return await interaction.response.send_message(i18n.get('errors.ticket_setup_first', interaction.guild.id), ephemeral=True)
        
        embed = discord.Embed(
            title="🎫 Hỗ Trợ Ticket",
            description="Cần hỗ trợ? Click vào nút bên dưới để tạo ticket!\n\n"
                       "**Lưu ý:**\n"
                       "• Mỗi người chỉ có thể tạo 1 ticket tại một thời điểm\n"
                       "• Vui lòng mô tả vấn đề rõ ràng\n"
                       "• Staff sẽ phản hồi sớm nhất có thể",
            color=discord.Color.blue()
        )
        embed.set_footer(text="Click 🎫 để tạo ticket mới")
        
        view = TicketPanelView(self)
        
        await channel.send(embed=embed, view=view)
        await interaction.response.send_message(i18n.get('tickets.panel_created', interaction.guild.id), ephemeral=True)
        
    async def create_ticket(self, interaction: discord.Interaction):
        """Tạo ticket channel"""
        guild_id = str(interaction.guild.id)
        user_id = str(interaction.user.id)
        
        if guild_id not in self.config:
            return await interaction.response.send_message("❌ Ticket system chưa được thiết lập!", ephemeral=True)
        
        # Check if user already has a ticket
        if guild_id in self.tickets:
            for ticket_id, ticket_data in self.tickets[guild_id].items():
                if ticket_data['user_id'] == user_id and ticket_data['status'] == 'open':
                    channel = interaction.guild.get_channel(int(ticket_data['channel_id']))
                    if channel:
                        return await interaction.response.send_message(
                            f"❌ Bạn đã có ticket đang mở: {channel.mention}",
                            ephemeral=True
                        )
        
        config = self.config[guild_id]
        category = interaction.guild.get_channel(int(config['category_id']))
        
        if not category:
            return await interaction.response.send_message("❌ Không tìm thấy category!", ephemeral=True)
        
        # Increment ticket counter
        config['ticket_counter'] += 1
        ticket_number = config['ticket_counter']
        self.save_config()
        
        # Create channel
        overwrites = {
            interaction.guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
            interaction.guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True)
        }
        
        # Add support role
        if config.get('support_role_id'):
            support_role = interaction.guild.get_role(int(config['support_role_id']))
            if support_role:
                overwrites[support_role] = discord.PermissionOverwrite(view_channel=True, send_messages=True)
        
        channel = await category.create_text_channel(
            name=f"ticket-{ticket_number}",
            overwrites=overwrites
        )
        
        # Save ticket data
        if guild_id not in self.tickets:
            self.tickets[guild_id] = {}
        
        ticket_id = str(channel.id)
        self.tickets[guild_id][ticket_id] = {
            'user_id': user_id,
            'channel_id': channel.id,
            'ticket_number': ticket_number,
            'created_at': datetime.datetime.now().isoformat(),
            'status': 'open'
        }
        self.save_tickets()
        
        # Send welcome message
        embed = discord.Embed(
            title=f"🎫 Ticket #{ticket_number}",
            description=f"Chào {interaction.user.mention}!\n\n"
                       f"Staff sẽ hỗ trợ bạn sớm nhất có thể.\n"
                       f"Vui lòng mô tả vấn đề của bạn.",
            color=discord.Color.green()
        )
        embed.set_footer(text="Sử dụng /close để đóng ticket")
        
        view = TicketControlView(self)
        
        await channel.send(
            content=interaction.user.mention + (f" {support_role.mention}" if config.get('support_role_id') else ""),
            embed=embed,
            view=view
        )
        
        await interaction.response.send_message(
            f"✅ Đã tạo ticket: {channel.mention}",
            ephemeral=True
        )
        
        # Log
        await self.log_ticket_action(interaction.guild, "Ticket Created", f"User: {interaction.user.mention}\nTicket: {channel.mention}")
        
    async def close_ticket(self, interaction: discord.Interaction, reason: str = "Không có lý do"):
        """Đóng ticket"""
        guild_id = str(interaction.guild.id)
        channel_id = str(interaction.channel.id)
        
        if guild_id not in self.tickets or channel_id not in self.tickets[guild_id]:
            return await interaction.response.send_message("❌ Đây không phải ticket channel!", ephemeral=True)
        
        ticket_data = self.tickets[guild_id][channel_id]
        
        # Create transcript
        transcript = await self.create_transcript(interaction.channel)
        
        # Update ticket status
        ticket_data['status'] = 'closed'
        ticket_data['closed_by'] = str(interaction.user.id)
        ticket_data['closed_at'] = datetime.datetime.now().isoformat()
        ticket_data['close_reason'] = reason
        self.save_tickets()
        
        # Send closing message
        embed = discord.Embed(
            title="🔒 Ticket Đang Đóng",
            description=f"Ticket sẽ bị xóa sau 5 giây...\n**Lý do:** {reason}",
            color=discord.Color.red()
        )
        
        await interaction.response.send_message(embed=embed)
        
        # Log
        log_embed = discord.Embed(
            title="🔒 Ticket Closed",
            color=discord.Color.red(),
            timestamp=datetime.datetime.now()
        )
        log_embed.add_field(name="Ticket", value=f"#{ticket_data['ticket_number']}", inline=True)
        log_embed.add_field(name="Closed by", value=interaction.user.mention, inline=True)
        log_embed.add_field(name="Reason", value=reason, inline=False)
        
        if transcript:
            log_embed.add_field(name="Messages", value=f"{len(transcript)} messages", inline=True)
        
        await self.log_ticket_action(interaction.guild, embed=log_embed)
        
        # Delete channel after 5 seconds
        import asyncio
        await asyncio.sleep(5)
        await interaction.channel.delete()
        
    async def create_transcript(self, channel):
        """Tạo transcript của ticket"""
        messages = []
        async for message in channel.history(limit=None, oldest_first=True):
            messages.append({
                'author': str(message.author),
                'content': message.content,
                'timestamp': message.created_at.isoformat()
            })
        return messages
        
    async def log_ticket_action(self, guild, title: str = None, description: str = None, embed: discord.Embed = None):
        """Log ticket action"""
        guild_id = str(guild.id)
        
        if guild_id not in self.config or not self.config[guild_id].get('log_channel_id'):
            return
        
        log_channel = guild.get_channel(int(self.config[guild_id]['log_channel_id']))
        if not log_channel:
            return
        
        if embed:
            await log_channel.send(embed=embed)
        else:
            log_embed = discord.Embed(
                title=title,
                description=description,
                color=discord.Color.blue(),
                timestamp=datetime.datetime.now()
            )
            await log_channel.send(embed=log_embed)
            
    @app_commands.command(name="close", description="Đóng ticket hiện tại")
    @app_commands.describe(reason="Lý do đóng ticket")
    async def close(self, interaction: discord.Interaction, reason: str = "Không có lý do"):
        await self.close_ticket(interaction, reason)
        
    @app_commands.command(name="add", description="Thêm người vào ticket")
    @app_commands.describe(member="Thành viên cần thêm")
    async def add_to_ticket(self, interaction: discord.Interaction, member: discord.Member):
        guild_id = str(interaction.guild.id)
        channel_id = str(interaction.channel.id)
        
        if guild_id not in self.tickets or channel_id not in self.tickets[guild_id]:
            return await interaction.response.send_message("❌ Đây không phải ticket channel!", ephemeral=True)
        
        await interaction.channel.set_permissions(member, view_channel=True, send_messages=True)
        
        await interaction.response.send_message(f"✅ Đã thêm {member.mention} vào ticket!")
        
    @app_commands.command(name="remove", description="Xóa người khỏi ticket")
    @app_commands.describe(member="Thành viên cần xóa")
    async def remove_from_ticket(self, interaction: discord.Interaction, member: discord.Member):
        guild_id = str(interaction.guild.id)
        channel_id = str(interaction.channel.id)
        
        if guild_id not in self.tickets or channel_id not in self.tickets[guild_id]:
            return await interaction.response.send_message("❌ Đây không phải ticket channel!", ephemeral=True)
        
        await interaction.channel.set_permissions(member, overwrite=None)
        
        await interaction.response.send_message(f"✅ Đã xóa {member.mention} khỏi ticket!")

class TicketPanelView(discord.ui.View):
    """View cho ticket panel"""
    def __init__(self, cog):
        super().__init__(timeout=None)
        self.cog = cog
        
    @discord.ui.button(label="Tạo Ticket", style=discord.ButtonStyle.primary, emoji="🎫", custom_id="create_ticket")
    async def create_ticket_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.cog.create_ticket(interaction)

class TicketControlView(discord.ui.View):
    """View cho ticket control"""
    def __init__(self, cog):
        super().__init__(timeout=None)
        self.cog = cog
        
    @discord.ui.button(label="Đóng Ticket", style=discord.ButtonStyle.danger, emoji="🔒", custom_id="close_ticket")
    async def close_ticket_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self.cog.close_ticket(interaction)

async def setup(bot):
    await bot.add_cog(Tickets(bot))

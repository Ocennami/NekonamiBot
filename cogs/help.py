import discord
from discord.ext import commands
from discord import app_commands
from typing import Optional
from i18n import i18n

class Help(commands.Cog):
    """❓ Hệ thống trợ giúp và hướng dẫn"""
    
    def __init__(self, bot):
        self.bot = bot
        
    @app_commands.command(name="help", description="Xem danh sách lệnh và hướng dẫn")
    @app_commands.describe(category="Chọn danh mục cụ thể")
    @app_commands.choices(category=[
        app_commands.Choice(name="🛡️ Moderation (Quản lý)", value="moderation"),
        app_commands.Choice(name="🎭 Roles (Vai trò)", value="roles"),
        app_commands.Choice(name="🔧 Utilities (Tiện ích)", value="utilities"),
        app_commands.Choice(name="🎮 Fun (Giải trí)", value="fun"),
        app_commands.Choice(name="🎉 Welcome (Chào mừng)", value="welcome"),
        app_commands.Choice(name="📝 Logging (Log)", value="logging"),
        app_commands.Choice(name="📈 Leveling (Cấp độ)", value="leveling"),
        app_commands.Choice(name="🎫 Tickets (Hỗ trợ)", value="tickets"),
        app_commands.Choice(name="🎵 Music (Nhạc)", value="music"),
    ])
    async def help_command(self, interaction: discord.Interaction, category: Optional[app_commands.Choice[str]] = None):
        if category:
            await self.show_category(interaction, category.value)
        else:
            await self.show_main_help(interaction)
            
    async def show_main_help(self, interaction: discord.Interaction):
        """Hiển thị menu help chính"""
        embed = discord.Embed(
            title="🤖 NekonamiBot - Trợ Giúp",
            description="Bot Discord đa năng với nhiều tính năng quản lý server!\n\nSử dụng `/help <category>` để xem chi tiết từng danh mục.",
            color=discord.Color.blue()
        )
        
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        
        categories = {
            "🛡️ Moderation": "Quản lý và kiểm duyệt server",
            "🎭 Roles": "Quản lý vai trò",
            "🔧 Utilities": "Tiện ích và thông tin",
            "🎮 Fun": "Lệnh giải trí và mini game",
            "🎉 Welcome": "Hệ thống chào mừng",
            "📝 Logging": "Ghi log sự kiện server",
            "📈 Leveling": "Hệ thống cấp độ XP",
            "🎫 Tickets": "Hệ thống ticket hỗ trợ",
            "🎵 Music": "Phát nhạc từ YouTube"
        }
        
        for cat, desc in categories.items():
            embed.add_field(name=cat, value=desc, inline=True)
        
        embed.add_field(
            name="📌 Thông tin",
            value=f"**Prefix:** `/` (Slash Commands)\n**Servers:** {len(self.bot.guilds)}\n**Commands:** {len(self.bot.tree.get_commands())}",
            inline=False
        )
        
        embed.set_footer(text="Sử dụng /help <category> để xem chi tiết")
        
        await interaction.response.send_message(embed=embed)
        
    async def show_category(self, interaction: discord.Interaction, category: str):
        """Hiển thị lệnh của từng danh mục"""
        embeds = {
            "moderation": self.get_moderation_embed(),
            "roles": self.get_roles_embed(),
            "utilities": self.get_utilities_embed(),
            "fun": self.get_fun_embed(),
            "welcome": self.get_welcome_embed(),
            "logging": self.get_logging_embed(),
            "leveling": self.get_leveling_embed(),
            "tickets": self.get_tickets_embed(),
            "music": self.get_music_embed()
        }
        
        embed = embeds.get(category)
        if embed:
            await interaction.response.send_message(embed=embed)
            
    def get_moderation_embed(self):
        """Embed cho Moderation commands"""
        embed = discord.Embed(
            title="🛡️ Moderation Commands",
            description="Các lệnh quản lý và kiểm duyệt server",
            color=discord.Color.red()
        )
        
        commands = {
            "/kick": "Kick thành viên khỏi server",
            "/ban": "Ban thành viên khỏi server",
            "/unban": "Unban thành viên bằng ID",
            "/timeout": "Timeout thành viên (tắt tiếng)",
            "/untimeout": "Gỡ timeout cho thành viên",
            "/clear": "Xóa tin nhắn (1-100)",
            "/warn": "Cảnh cáo thành viên",
            "/slowmode": "Đặt slowmode cho kênh",
            "/lock": "Khóa kênh (không cho gửi tin)",
            "/unlock": "Mở khóa kênh",
            "/nuke": "Xóa và tạo lại kênh"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        return embed
        
    def get_roles_embed(self):
        """Embed cho Role commands"""
        embed = discord.Embed(
            title="🎭 Role Commands",
            description="Các lệnh quản lý vai trò",
            color=discord.Color.purple()
        )
        
        commands = {
            "/addrole": "Thêm vai trò cho thành viên",
            "/removerole": "Gỡ vai trò khỏi thành viên",
            "/createrole": "Tạo vai trò mới",
            "/deleterole": "Xóa vai trò",
            "/roleinfo": "Xem thông tin vai trò",
            "/roles": "Danh sách tất cả vai trò",
            "/roleall": "Thêm vai trò cho tất cả thành viên"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        return embed
        
    def get_utilities_embed(self):
        """Embed cho Utility commands"""
        embed = discord.Embed(
            title="🔧 Utility Commands",
            description="Các lệnh tiện ích và thông tin",
            color=discord.Color.blue()
        )
        
        commands = {
            "/serverinfo": "Xem thông tin server",
            "/userinfo": "Xem thông tin người dùng",
            "/botinfo": "Xem thông tin bot",
            "/avatar": "Xem avatar người dùng",
            "/banner": "Xem banner server",
            "/ping": "Kiểm tra độ trễ bot",
            "/emojis": "Danh sách emoji server"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        return embed
        
    def get_fun_embed(self):
        """Embed cho Fun commands"""
        embed = discord.Embed(
            title="🎮 Fun Commands",
            description="Các lệnh giải trí và mini game",
            color=discord.Color.gold()
        )
        
        commands = {
            "/8ball": "Hỏi quả cầu may mắn",
            "/coinflip": "Tung đồng xu",
            "/dice": "Tung xúc xắc",
            "/random": "Số ngẫu nhiên",
            "/choose": "Chọn ngẫu nhiên từ danh sách",
            "/meme": "Ảnh meme ngẫu nhiên",
            "/joke": "Câu đùa ngẫu nhiên",
            "/rps": "Kéo búa bao với bot",
            "/say": "Bot nói lại tin nhắn",
            "/embed": "Tạo embed đẹp"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        return embed
        
    def get_welcome_embed(self):
        """Embed cho Welcome commands"""
        embed = discord.Embed(
            title="🎉 Welcome Commands",
            description="Các lệnh thiết lập hệ thống chào mừng",
            color=discord.Color.green()
        )
        
        commands = {
            "/setwelcome": "Thiết lập kênh chào mừng",
            "/setgoodbye": "Thiết lập kênh tạm biệt",
            "/setautorole": "Thiết lập vai trò tự động",
            "/togglewelcome": "Bật/tắt welcome",
            "/togglegoodbye": "Bật/tắt goodbye"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        embed.add_field(
            name="📝 Variables",
            value="`{mention}` - Tag thành viên\n`{user}` - Tên thành viên\n`{server}` - Tên server\n`{count}` - Số thành viên",
            inline=False
        )
        
        return embed
        
    def get_logging_embed(self):
        """Embed cho Logging"""
        embed = discord.Embed(
            title="📝 Logging System",
            description="Hệ thống log tự động các sự kiện",
            color=discord.Color.orange()
        )
        
        features = {
            "🗑️ Message Delete": "Log tin nhắn bị xóa",
            "✏️ Message Edit": "Log tin nhắn chỉnh sửa",
            "👋 Member Join": "Log thành viên tham gia",
            "🚪 Member Leave": "Log thành viên rời đi",
            "📝 Nickname Change": "Log đổi nickname",
            "🎭 Role Change": "Log thay đổi vai trò",
            "🔨 Ban/Unban": "Log ban và unban",
            "📢 Channel Create/Delete": "Log tạo/xóa kênh"
        }
        
        for feature, desc in features.items():
            embed.add_field(name=feature, value=desc, inline=False)
        
        embed.add_field(
            name="⚙️ Cài đặt",
            value="Tạo kênh tên `logs`, `bot-logs` hoặc `server-logs` để bot tự động ghi log!",
            inline=False
        )
        
        return embed
    
    def get_leveling_embed(self):
        """Embed cho Leveling commands"""
        embed = discord.Embed(
            title="📈 Leveling Commands",
            description="Hệ thống cấp độ và kinh nghiệm",
            color=discord.Color.gold()
        )
        
        commands = {
            "/rank": "Xem rank và level của bạn",
            "/leaderboard": "Bảng xếp hạng server",
            "/setxp": "Đặt XP cho thành viên (Admin)",
            "/addxp": "Thêm XP cho thành viên (Admin)",
            "/levelrole": "Đặt vai trò thưởng khi đạt level (Admin)",
            "/levelconfig": "Cấu hình hệ thống leveling (Admin)",
            "/resetlevels": "Reset toàn bộ dữ liệu level (Admin)"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        embed.add_field(
            name="ℹ️ Cách hoạt động",
            value="• Nhận XP khi gửi tin nhắn (cooldown 60s)\n• Cộng 15-25 XP mỗi tin nhắn\n• Tự động thông báo khi level up\n• Có thể đặt vai trò thưởng cho level",
            inline=False
        )
        
        return embed
    
    def get_tickets_embed(self):
        """Embed cho Ticket commands"""
        embed = discord.Embed(
            title="🎫 Ticket Commands",
            description="Hệ thống ticket hỗ trợ",
            color=discord.Color.green()
        )
        
        commands = {
            "/ticketsetup": "Thiết lập hệ thống ticket (Admin)",
            "/ticketpanel": "Tạo panel để user tạo ticket (Admin)",
            "/close": "Đóng ticket hiện tại",
            "/add": "Thêm người vào ticket",
            "/remove": "Xóa người khỏi ticket"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        embed.add_field(
            name="ℹ️ Cách sử dụng",
            value="1. Admin dùng `/ticketsetup` để cài đặt\n2. Admin dùng `/ticketpanel` tạo nút tạo ticket\n3. User click nút để tạo ticket riêng\n4. Staff hỗ trợ trong ticket channel\n5. Đóng ticket bằng `/close`",
            inline=False
        )
        
        return embed
    
    def get_music_embed(self):
        """Embed cho Music commands"""
        embed = discord.Embed(
            title="🎵 Music Commands",
            description="Phát nhạc từ YouTube",
            color=discord.Color.purple()
        )
        
        commands = {
            "/play": "Phát nhạc (tên hoặc URL YouTube)",
            "/pause": "Tạm dừng nhạc",
            "/resume": "Tiếp tục phát",
            "/skip": "Bỏ qua bài hiện tại",
            "/stop": "Dừng phát và xóa queue",
            "/disconnect": "Ngắt kết nối khỏi voice",
            "/queue": "Xem hàng đợi nhạc",
            "/nowplaying": "Xem bài đang phát",
            "/volume": "Điều chỉnh âm lượng (0-100)",
            "/loop": "Bật/tắt loop bài hiện tại",
            "/loopqueue": "Bật/tắt loop toàn bộ queue",
            "/shuffle": "Xáo trộn queue",
            "/clear": "Xóa toàn bộ queue"
        }
        
        for cmd, desc in commands.items():
            embed.add_field(name=cmd, value=desc, inline=False)
        
        embed.add_field(
            name="ℹ️ Lưu ý",
            value="• Phải vào voice channel trước khi dùng `/play`\n• Hỗ trợ YouTube URL và tìm kiếm tên bài\n• Queue tự động phát tiếp",
            inline=False
        )
        
        return embed
    
    # About command
    @app_commands.command(name="about", description="Thông tin về bot")
    async def about(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="🤖 NekonamiBot",
            description="Bot Discord đa năng với nhiều tính năng quản lý server tốt nhất!",
            color=discord.Color.blue()
        )
        
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)
        
        embed.add_field(
            name="✨ Tính năng",
            value="• Quản lý server (kick, ban, timeout...)\n• Quản lý vai trò tự động\n• Hệ thống welcome/goodbye\n• Log sự kiện chi tiết\n• Lệnh giải trí đa dạng\n• Tiện ích thông tin server\n• Hệ thống leveling XP\n• Ticket hỗ trợ\n• Music player YouTube",
            inline=False
        )
        
        embed.add_field(
            name="📊 Thống kê",
            value=f"**Servers:** {len(self.bot.guilds)}\n**Users:** {sum(g.member_count for g in self.bot.guilds)}\n**Commands:** {len(self.bot.tree.get_commands())}",
            inline=True
        )
        
        embed.add_field(
            name="🔗 Links",
            value="[Support Server](https://discord.gg/your-invite)\n[Invite Bot](https://discord.com/api/oauth2/authorize?client_id=YOUR_CLIENT_ID&permissions=8&scope=bot%20applications.commands)",
            inline=True
        )
        
        embed.set_footer(text="Made with ❤️ using discord.py")
        
        await interaction.response.send_message(embed=embed)
        
    # Invite command
    @app_commands.command(name="invite", description="Link mời bot vào server của bạn")
    async def invite(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="📨 Mời Bot",
            description=f"[Click để mời {self.bot.user.name}](https://discord.com/api/oauth2/authorize?client_id={self.bot.user.id}&permissions=8&scope=bot%20applications.commands)",
            color=discord.Color.blue()
        )
        
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Help(bot))

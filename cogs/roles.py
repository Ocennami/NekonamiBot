import discord
from discord.ext import commands
from discord import app_commands
from typing import Optional
from i18n import i18n

class Roles(commands.Cog):
    """🎭 Quản lý vai trò và auto-role"""
    
    def __init__(self, bot):
        self.bot = bot
        
    # Add role to member
    @app_commands.command(name="addrole", description="Thêm vai trò cho thành viên")
    @app_commands.describe(member="Thành viên cần thêm vai trò", role="Vai trò cần thêm")
    @app_commands.checks.has_permissions(manage_roles=True)
    async def addrole(self, interaction: discord.Interaction, member: discord.Member, role: discord.Role):
        guild_id = interaction.guild.id
        if role >= interaction.guild.me.top_role:
            return await interaction.response.send_message(i18n.get('errors.bot_higher_role', guild_id, action='add'), ephemeral=True)
        
        if role in member.roles:
            return await interaction.response.send_message(i18n.get('errors.already_has_role', guild_id, member=member.mention, role=role.mention), ephemeral=True)
        
        await member.add_roles(role)
        
        embed = discord.Embed(
            title=i18n.get('roles.add_title', guild_id),
            color=discord.Color.green(),
            description=f"**{i18n.get('common.member', guild_id)}:** {member.mention}\n**{i18n.get('common.role', guild_id)}:** {role.mention}\n**{i18n.get('common.executor', guild_id)}:** {interaction.user.mention}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Remove role from member
    @app_commands.command(name="removerole", description="Gỡ vai trò khỏi thành viên")
    @app_commands.describe(member="Thành viên cần gỡ vai trò", role="Vai trò cần gỡ")
    @app_commands.checks.has_permissions(manage_roles=True)
    async def removerole(self, interaction: discord.Interaction, member: discord.Member, role: discord.Role):
        if role not in member.roles:
            return await interaction.response.send_message(f"❌ {member.mention} không có vai trò {role.mention}!", ephemeral=True)
        
        await member.remove_roles(role)
        
        embed = discord.Embed(
            title="✅ Đã Gỡ Vai Trò",
            color=discord.Color.orange(),
            description=f"**Thành viên:** {member.mention}\n**Vai trò:** {role.mention}\n**Người thực hiện:** {interaction.user.mention}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Create role
    @app_commands.command(name="createrole", description="Tạo vai trò mới")
    @app_commands.describe(name="Tên vai trò", color="Màu (hex code, ví dụ: #ff0000)")
    @app_commands.checks.has_permissions(manage_roles=True)
    async def createrole(self, interaction: discord.Interaction, name: str, color: Optional[str] = None):
        role_color = discord.Color.default()
        
        if color:
            try:
                role_color = discord.Color(int(color.replace("#", ""), 16))
            except:
                return await interaction.response.send_message("❌ Màu không hợp lệ! Sử dụng format: #ff0000", ephemeral=True)
        
        role = await interaction.guild.create_role(name=name, color=role_color)
        
        embed = discord.Embed(
            title="✅ Đã Tạo Vai Trò",
            color=role_color,
            description=f"**Vai trò:** {role.mention}\n**Người tạo:** {interaction.user.mention}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Delete role
    @app_commands.command(name="deleterole", description="Xóa vai trò")
    @app_commands.describe(role="Vai trò cần xóa")
    @app_commands.checks.has_permissions(manage_roles=True)
    async def deleterole(self, interaction: discord.Interaction, role: discord.Role):
        if role >= interaction.guild.me.top_role:
            return await interaction.response.send_message("❌ Bot không thể xóa vai trò này!", ephemeral=True)
        
        role_name = role.name
        await role.delete()
        
        embed = discord.Embed(
            title="✅ Đã Xóa Vai Trò",
            color=discord.Color.red(),
            description=f"**Vai trò:** {role_name}\n**Người xóa:** {interaction.user.mention}"
        )
        await interaction.response.send_message(embed=embed)
        
    # Role info
    @app_commands.command(name="roleinfo", description="Xem thông tin vai trò")
    @app_commands.describe(role="Vai trò cần xem thông tin")
    async def roleinfo(self, interaction: discord.Interaction, role: discord.Role):
        embed = discord.Embed(
            title=f"📋 Thông Tin Vai Trò: {role.name}",
            color=role.color
        )
        embed.add_field(name="ID", value=role.id, inline=True)
        embed.add_field(name="Màu", value=str(role.color), inline=True)
        embed.add_field(name="Vị trí", value=role.position, inline=True)
        embed.add_field(name="Số thành viên", value=len(role.members), inline=True)
        embed.add_field(name="Mention", value=f"`{role.mention}`", inline=True)
        embed.add_field(name="Hoisted", value="✅" if role.hoist else "❌", inline=True)
        embed.add_field(name="Mentionable", value="✅" if role.mentionable else "❌", inline=True)
        embed.add_field(name="Managed", value="✅" if role.managed else "❌", inline=True)
        embed.add_field(name="Ngày tạo", value=f"<t:{int(role.created_at.timestamp())}:R>", inline=False)
        
        await interaction.response.send_message(embed=embed)
        
    # List all roles
    @app_commands.command(name="roles", description="Danh sách tất cả vai trò trong server")
    async def roles(self, interaction: discord.Interaction):
        roles = sorted(interaction.guild.roles[1:], key=lambda r: r.position, reverse=True)
        
        embed = discord.Embed(
            title=f"🎭 Danh Sách Vai Trò ({len(roles)})",
            color=discord.Color.blue(),
            description="\n".join([f"{i+1}. {role.mention} - {len(role.members)} thành viên" for i, role in enumerate(roles[:25])])
        )
        
        if len(roles) > 25:
            embed.set_footer(text=f"Và {len(roles) - 25} vai trò khác...")
        
        await interaction.response.send_message(embed=embed)
        
    # Role all (add role to all members)
    @app_commands.command(name="roleall", description="Thêm vai trò cho tất cả thành viên")
    @app_commands.describe(role="Vai trò cần thêm cho tất cả")
    @app_commands.checks.has_permissions(administrator=True)
    async def roleall(self, interaction: discord.Interaction, role: discord.Role):
        if role >= interaction.guild.me.top_role:
            return await interaction.response.send_message("❌ Bot không thể thêm vai trò này!", ephemeral=True)
        
        await interaction.response.defer()
        
        count = 0
        for member in interaction.guild.members:
            if role not in member.roles and not member.bot:
                try:
                    await member.add_roles(role)
                    count += 1
                except:
                    pass
        
        embed = discord.Embed(
            title="✅ Hoàn Thành",
            color=discord.Color.green(),
            description=f"Đã thêm vai trò {role.mention} cho {count} thành viên!"
        )
        await interaction.followup.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Roles(bot))

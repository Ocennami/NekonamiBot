import discord
from discord.ext import commands
from discord import app_commands
from i18n import i18n


class Settings(commands.Cog):
    """⚙️ Bot settings and configuration"""
    
    def __init__(self, bot):
        self.bot = bot
        
    @app_commands.command(name="language", description="Change bot language for this server")
    @app_commands.describe(language="Select language")
    @app_commands.choices(language=[
        app_commands.Choice(name="🇻🇳 Tiếng Việt (Vietnamese)", value="vi"),
        app_commands.Choice(name="🇬🇧 English", value="en")
    ])
    @app_commands.checks.has_permissions(administrator=True)
    async def language(self, interaction: discord.Interaction, language: app_commands.Choice[str]):
        guild_id = interaction.guild.id
        lang_code = language.value
        
        # Set the language
        i18n.set_guild_language(guild_id, lang_code)
        
        # Get translated response using new language
        lang_name = i18n.get_language_name(lang_code)
        message = i18n.get('settings.language_changed', guild_id, language=lang_name)
        
        embed = discord.Embed(
            title=i18n.get('settings.language_title', guild_id),
            description=message,
            color=discord.Color.green()
        )
        
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name="currentlang", description="View current language setting")
    async def currentlang(self, interaction: discord.Interaction):
        guild_id = interaction.guild.id
        lang_code = i18n.get_guild_language(guild_id)
        lang_name = i18n.get_language_name(lang_code)
        
        message = i18n.get('settings.current_language', guild_id, language=lang_name)
        
        embed = discord.Embed(
            title=i18n.get('settings.language_title', guild_id),
            description=message,
            color=discord.Color.blue()
        )
        
        await interaction.response.send_message(embed=embed)


async def setup(bot):
    await bot.add_cog(Settings(bot))

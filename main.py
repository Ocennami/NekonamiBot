import discord
from discord.ext import commands
from discord import app_commands
import logging
from dotenv import load_dotenv
import os
import asyncio
from pathlib import Path
from i18n import i18n

# Load environment variables
load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

# Setup logging
handler = logging.FileHandler(filename='bot.log', encoding='utf-8', mode='w')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s:%(levelname)s:%(name)s: %(message)s',
    handlers=[handler, logging.StreamHandler()] 
)

logger = logging.getLogger('NekonamiBot')
logging.getLogger('discord').setLevel(logging.WARNING)
logging.getLogger('discord.http').setLevel(logging.WARNING)
logging.getLogger('discord.gateway').setLevel(logging.WARNING)

# Bot intents
intents = discord.Intents.all()

class NekonamiBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix=commands.when_mentioned_or('!'),
            intents=intents,
            help_command=None,
            case_insensitive=True
        )
        self.logger = logger
        self.i18n = i18n  # Add i18n to bot instance
        
    async def setup_hook(self):
        """Load all cogs"""
        self.logger.info("Loading extensions...")
        
        # Create cogs directory if it doesn't exist
        cogs_dir = Path("cogs")
        cogs_dir.mkdir(exist_ok=True)
        
        # Load all cog files
        for filepath in cogs_dir.glob("*.py"):
            if filepath.name.startswith("_"):
                continue
            try:
                cog_name = filepath.stem
                await self.load_extension(f"cogs.{cog_name}")
                self.logger.info(f"✅ Loaded cog: {cog_name}")
            except Exception as e:
                self.logger.error(f"❌ Failed to load cog {filepath.name}: {e}")
        
        self.logger.info("Syncing command tree...")
        await self.tree.sync()
        self.logger.info("✅ Commands synced!")
        
    async def on_ready(self):
        """Bot ready event"""
        self.logger.info(f'🤖 {self.user.name} (ID: {self.user.id}) is now online!')
        self.logger.info(f'📊 Connected to {len(self.guilds)} server(s)')
        self.logger.info(f'👥 Serving {sum(g.member_count for g in self.guilds)} users')
        
        # Set bot status
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="Want to be pampered<33"
            ),
            status=discord.Status.online
        )
        
    async def on_command_error(self, ctx, error):
        """Global error handler"""
        guild_id = ctx.guild.id if ctx.guild else None
        
        if isinstance(error, commands.CommandNotFound):
            return
        elif isinstance(error, commands.MissingPermissions):
            await ctx.send(i18n.get('errors.no_permission', guild_id))
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.send(i18n.get('errors.missing_argument', guild_id, param=error.param.name))
        elif isinstance(error, commands.BadArgument):
            await ctx.send(i18n.get('errors.bad_argument', guild_id))
        else:
            self.logger.error(f"Error in command {ctx.command}: {error}")
            await ctx.send(i18n.get('errors.generic_error', guild_id, error=str(error)[:100]))

# Create bot instance
bot = NekonamiBot()

# Run bot
async def main():
    async with bot:
        await bot.start(TOKEN)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")

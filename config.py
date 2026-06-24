#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KD MANAGER BOT - Configuration File
Edit this file to customize bot settings
"""

import os

# ═══════════════════════════════════════
# BOT CONFIGURATION
# ═══════════════════════════════════════

# Bot token from @BotFather (can be overridden by environment variable)
BOT_TOKEN = os.environ.get('BOT_TOKEN', '')

# Owner configuration
OWNER_ID = 1630422629,8994613565 # Your Telegram user ID
OWNER_USERNAME = "KD853"  # Your Telegram username (without @)

# Bot information
BOT_NAME = "KD MANAGER"
BOT_VERSION = "2.0"

# ═══════════════════════════════════════
# DATABASE CONFIGURATION
# ═══════════════════════════════════════

# Database file name
DB_NAME = os.environ.get('DB_NAME', 'bot_database.db')

# Auto backup settings
AUTO_BACKUP = True
BACKUP_INTERVAL_HOURS = 24  # Backup every 24 hours

# ═══════════════════════════════════════
# LOGGING CONFIGURATION
# ═══════════════════════════════════════

# Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')

# Log file name
LOG_FILE = 'bot.log'

# Log retention (days)
LOG_RETENTION_DAYS = 30

# ═══════════════════════════════════════
# ANTI-SPAM CONFIGURATION
# ═══════════════════════════════════════

# Flood protection
FLOOD_LIMIT = 5  # Maximum messages
FLOOD_TIME = 5  # In seconds
FLOOD_MUTE_DURATION = 300  # Mute duration in seconds (5 minutes)

# Rate limiting
RATE_LIMIT_DELAY = 2  # Seconds between commands

# Link detection patterns
LINK_PATTERNS = [
    r'https?://',
    r't\.me/',
    r'@\w+',
    r'telegram\.me/'
]

# ═══════════════════════════════════════
# WARNING SYSTEM
# ═══════════════════════════════════════

# Default maximum warnings before action
DEFAULT_MAX_WARNS = 3

# Action on max warnings: 'ban', 'kick', 'mute'
WARN_ACTION = 'ban'

# Mute duration if WARN_ACTION is 'mute' (seconds)
WARN_MUTE_DURATION = 3600  # 1 hour

# ═══════════════════════════════════════
# WELCOME SYSTEM
# ═══════════════════════════════════════

# Default welcome message
DEFAULT_WELCOME_MESSAGE = """
✨ **WELCOME TO KD SERVICE** ✨

👋 Welcome {mention}!

👑 Owner: @KD853
💻 Developer: @KD853

Please read group rules and enjoy your stay!
"""

# Default goodbye message
DEFAULT_GOODBYE_MESSAGE = """
👋 Goodbye {first_name}!
Hope to see you again!
"""

# Welcome message delete after (seconds, 0 = never)
WELCOME_DELETE_AFTER = 0

# ═══════════════════════════════════════
# GROUP SETTINGS DEFAULTS
# ═══════════════════════════════════════

DEFAULT_GROUP_SETTINGS = {
    'welcome_enabled': True,
    'goodbye_enabled': False,
    'antiflood': True,
    'antilink': False,
    'antiforward': False,
    'max_warns': DEFAULT_MAX_WARNS,
    'welcome_message': DEFAULT_WELCOME_MESSAGE,
    'goodbye_message': DEFAULT_GOODBYE_MESSAGE,
}

# ═══════════════════════════════════════
# FEATURE TOGGLES
# ═══════════════════════════════════════

# Enable/disable features
FEATURES = {
    'welcome_system': True,
    'warning_system': True,
    'antispam_system': True,
    'filter_system': True,
    'notes_system': True,
    'rules_system': True,
    'report_system': True,
    'broadcast_system': True,
    'statistics': True,
}

# ═══════════════════════════════════════
# BUTTON CUSTOMIZATION
# ═══════════════════════════════════════

# Button emojis
BUTTON_EMOJIS = {
    'add_me': '➕',
    'commands': '📚',
    'about': 'ℹ️',
    'stats': '📊',
    'settings': '🔧',
    'owner': '👑',
    'admin': '👥',
    'warns': '⚠️',
    'antispam': '🛡️',
    'filters': '🎯',
    'notes': '📝',
    'rules': '📜',
    'user': '👤',
    'report': '🔔',
    'back': '⬅️',
    'home': '🏠',
}

# ═══════════════════════════════════════
# MESSAGE TEMPLATES
# ═══════════════════════════════════════

# Error messages
ERROR_MESSAGES = {
    'admin_only': '❌ This command is for admins only!',
    'bot_not_admin': '❌ I need to be an admin to perform this action!',
    'invalid_user': '❌ Invalid user ID!',
    'user_not_found': '❌ User not found!',
    'cannot_action_admin': '❌ I cannot perform this action on admins!',
    'rate_limited': '⚠️ Please wait before using this command again!',
    'no_permission': '❌ You do not have permission to use this command!',
    'generic_error': '❌ An error occurred. Please try again later.',
}

# Success messages
SUCCESS_MESSAGES = {
    'user_banned': '🔨 User has been banned!',
    'user_unbanned': '✅ User has been unbanned!',
    'user_kicked': '👢 User has been kicked!',
    'user_muted': '🔇 User has been muted!',
    'user_unmuted': '🔊 User has been unmuted!',
    'user_promoted': '⬆️ User has been promoted to admin!',
    'user_demoted': '⬇️ User has been demoted!',
    'message_pinned': '📌 Message pinned!',
    'message_unpinned': '📌 Message unpinned!',
    'settings_updated': '✅ Settings updated!',
}

# ═══════════════════════════════════════
# ADVANCED SETTINGS
# ═══════════════════════════════════════

# Delete service messages (user joined, left, etc.)
DELETE_SERVICE_MESSAGES = False

# Delete commands after execution
DELETE_COMMANDS = False

# Auto-delete bot responses after (seconds, 0 = never)
AUTO_DELETE_RESPONSE = 0

# Maximum purge messages at once
MAX_PURGE_MESSAGES = 100

# Broadcast delay between messages (seconds)
BROADCAST_DELAY = 0.05

# ═══════════════════════════════════════
# CUSTOMIZATION
# ═══════════════════════════════════════

# Custom start message (in private chat)
CUSTOM_START_MESSAGE = None  # Set to None to use default

# Custom help message
CUSTOM_HELP_MESSAGE = None  # Set to None to use default

# Custom about message
CUSTOM_ABOUT_MESSAGE = None  # Set to None to use default

# ═══════════════════════════════════════
# DEVELOPER OPTIONS
# ═══════════════════════════════════════

# Debug mode (more verbose logging)
DEBUG_MODE = False

# Print all updates (for development)
PRINT_UPDATES = False

# Allow commands in DMs only (set to True for private bot)
PRIVATE_BOT = False

# List of sudo users (user IDs who have owner-like permissions)
SUDO_USERS = [
    # OWNER_ID,  # Uncomment to add owner as sudo
    # 123456789,  # Add other user IDs here
]

# ═══════════════════════════════════════
# DO NOT EDIT BELOW THIS LINE
# ═══════════════════════════════════════

# Validate configuration
if not BOT_TOKEN:
    print("⚠️  WARNING: BOT_TOKEN is not set!")
    print("Please set BOT_TOKEN environment variable or edit config.py")

if not OWNER_ID:
    print("⚠️  WARNING: OWNER_ID is not set!")
    print("Please edit config.py and set your Telegram user ID")

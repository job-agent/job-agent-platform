"""Global error handler for the Telegram bot.

Telegram polling runs against ``api.telegram.org`` and is exposed to transient
network failures (DNS hiccups, connection resets). python-telegram-bot retries
these automatically, so they should be logged concisely rather than dumped as
full tracebacks. Without a registered error handler, PTB logs every such blip
with "No error handlers are registered, logging exception".
"""

import logging

from telegram import Update
from telegram.error import NetworkError, TimedOut
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle errors raised while processing updates.

    Transient network errors are logged as warnings (PTB retries them
    automatically); all other errors are logged with a full traceback.

    Args:
        update: The update that triggered the error (may be ``None``).
        context: Callback context whose ``error`` attribute holds the exception.
    """
    error = context.error

    if isinstance(error, (NetworkError, TimedOut)):
        logger.warning("Transient network error (will retry): %s", error)
        return

    chat_id = (
        update.effective_chat.id if isinstance(update, Update) and update.effective_chat else None
    )
    logger.error("Unhandled error while processing update (chat_id=%s)", chat_id, exc_info=error)

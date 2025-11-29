import httpx
import asyncio
from config import get_settings
from utils.logger import logger

settings = get_settings()

async def send_message_to_cliq(channel_id: str, text: str) -> None:
    """
    Sends a message to a Zoho Cliq channel or chat.
    """
    if not settings.ZOHO_BOT_TOKEN:
        logger.warning("ZOHO_BOT_TOKEN not set. Skipping message send.")
        return

    url = f"https://cliq.zoho.com/api/v2/channels/{channel_id}/messages"
    # Note: For direct chats, the URL might differ (e.g., /chats/{chat_id}/messages)
    # This is a simplified implementation assuming channel_id works for the context.
    # If chat_id is a direct chat, we might need to adjust logic.
    
    headers = {
        "Authorization": f"Zoho-oauthtoken {settings.ZOHO_BOT_TOKEN}",
        "Content-Type": "application/json"
    }
    
    payload = {"text": text}
    
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.post(url, json=payload, headers=headers, timeout=10.0)
            if resp.status_code == 429:
                logger.warning("Zoho Rate Limit hit. Retrying...")
                await asyncio.sleep(2)
                resp = await client.post(url, json=payload, headers=headers, timeout=10.0)
            
            resp.raise_for_status()
            logger.info(f"Sent message to {channel_id}: {text[:50]}...")
            
        except httpx.HTTPStatusError as e:
            logger.error(f"Zoho API Error: {e.response.text}")
        except Exception as e:
            logger.error(f"Zoho Send Error: {e}")

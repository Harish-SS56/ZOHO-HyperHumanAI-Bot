from fastapi import HTTPException, Security, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from config import get_settings

settings = get_settings()
security = HTTPBearer()

async def verify_webhook_signature(request: Request):
    """
    Verifies the Zoho Cliq webhook signature.
    """
    # Option 1: Shared Secret Header
    # Zoho often sends a specific header or query param. 
    # We'll assume a custom header X-ZOHO-SECRET for this implementation
    # or check a query param 'zapikey' if configured that way.
    
    # For this demo, we check a custom header or query param against WEBHOOK_SECRET
    secret = request.query_params.get("secret")
    if not secret:
        secret = request.headers.get("X-ZOHO-SECRET")
        
    if secret != settings.WEBHOOK_SECRET:
        raise HTTPException(status_code=401, detail="Invalid Webhook Secret")

async def get_current_user_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    """
    Simple Bearer token auth for the Frontend Widget.
    """
    if credentials.credentials != settings.WIDGET_API_TOKEN:
        raise HTTPException(status_code=403, detail="Invalid API Token")
    return credentials.credentials

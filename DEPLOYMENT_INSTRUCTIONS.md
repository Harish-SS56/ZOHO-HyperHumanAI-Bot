# HyperHuman AI - Testing & Deployment Instructions

## 🚀 Your Deployment Status

### ✅ What's Already Done:
- Backend deployed to Vercel: `https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app`
- PostgreSQL database on Neon (fully configured)
- All tables created: users, personas, messages, drafts, tasks, workflows, memory_events
- Frontend code ready to run on localhost

---

## 🔧 Fix Vercel Protection (CURRENT STEP)

### Option 1: Disable via Dashboard (Easiest)
1. Go to: https://vercel.com/8t6q2i4rkeudgjws-projects/backend/settings/deployment-protection
2. Find "Deployment Protection" or "Vercel Authentication"
3. Change to **"Disabled"** or **"Off"**
4. Click "Save"

### Option 2: Via Vercel CLI
```bash
vercel env add VERCEL_AUTHENTICATION_DISABLED
# Enter: true
# Select: Production
```

---

## 🧪 Testing Your System

### Step 1: Test the Webhook
Once you disable protection, run this test:

```bash
cd C:\Users\ASUS\Downloads\zohocliq-main\zohocliq-main\backend
python test_webhook.py
```

Expected result: `Status Code: 200` ✅

### Step 2: Start Frontend
```bash
cd C:\Users\ASUS\Downloads\zohocliq-main\zohocliq-main\frontend
npm run dev
```

Then open: http://localhost:3000/

### Step 3: Configure Zoho Bot

**Webhook URL for Zoho:**
```
https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app/cliq/webhook?secret=demo_secret_123
```

**How to configure:**
1. Go to Zoho Cliq Developer Console
2. Find your bot "HyperHuman AI"
3. Update "Message Handler" with the URL above
4. Click "Save"

### Step 4: Test with Real Messages

Send these test messages to your bot in Zoho Cliq:

```
1. "Hello! Can you help me?"
2. "Create a task: Follow up with client tomorrow"
3. "Schedule a meeting for next Monday"
```

---

## 📊 What Each Part Does

### Backend (Vercel)
- Receives messages from Zoho Cliq
- Analyzes messages with AI (OpenRouter + Gemini)
- Stores data in PostgreSQL
- Creates drafts/tasks based on AI decisions

### Frontend (Localhost)
- Dashboard to view all messages
- Manage your AI persona settings
- Review and edit AI-generated drafts
- Track tasks and commitments
- Configure workflows

### Database (Neon PostgreSQL)
- Stores all messages and conversations
- Saves AI-generated drafts
- Tracks tasks and commitments
- Maintains your persona profile
- Records workflow rules

---

## 🐛 Troubleshooting

### If webhook still returns 401:
```bash
# Test directly
curl -X POST https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app/cliq/webhook?secret=demo_secret_123 -H "Content-Type: application/json" -d "{\"text\":\"test\"}"
```

### If frontend won't start:
```bash
cd frontend
npm install
npm run dev
```

### If database connection fails:
- Check that environment variables are set in Vercel
- Verify Neon database is active
- Check DATABASE_URL in .env file

---

## 🎯 Next Steps After Testing

1. **Update API Keys:**
   - Replace `OPENROUTER_API_KEY` with your real key
   - Update `ZOHO_BOT_TOKEN` with actual token
   - Change `WEBHOOK_SECRET` to something secure

2. **Configure Your Persona:**
   - Open frontend dashboard
   - Go to "Persona" tab
   - Set your preferences, tone, and auto-reply rules

3. **Create Workflows:**
   - Define rules for automatic task creation
   - Set up auto-responses based on keywords
   - Configure urgency detection

4. **Monitor & Improve:**
   - Check drafts regularly
   - Review AI decisions
   - Adjust persona settings based on performance

---

## 📝 Important URLs

- **Backend API:** https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app
- **Frontend:** http://localhost:3000/
- **API Docs:** https://backend-6v3zwpwfh-8t6q2i4rkeudgjws-projects.vercel.app/docs
- **Vercel Dashboard:** https://vercel.com/8t6q2i4rkeudgjws-projects/backend
- **Neon Database:** https://console.neon.tech

---

## ✅ Success Checklist

- [ ] Vercel protection disabled
- [ ] Webhook test returns 200 OK
- [ ] Frontend running on localhost:3000
- [ ] Zoho bot configured with webhook URL
- [ ] Test message sent to bot
- [ ] Message appears in database
- [ ] Draft or task created based on message
- [ ] Can view data in frontend dashboard

---

## 🆘 Need Help?

If you get stuck:
1. Check the terminal for error messages
2. Test each component separately (backend, frontend, database)
3. Verify all environment variables are correct
4. Check Vercel logs: `vercel logs`

Good luck with your competition! 🚀

# Telegram Auto-Responder Bot — Setup Guide

## What this is
`telegram_bot.py` runs continuously and watches your group(s) for:
- Messages that @-mention @Clearxj_bot
- Replies to a message the bot sent

When either happens, it sends an automatic reply. Edit the `reply_text` line
inside `telegram_bot.py` to change what it says.

## 1. Get your bot token
You already have this bot set up (via BotFather, used by AnythingMCP). To find
the token again if you don't have it saved:
1. Open Telegram, message **@BotFather**
2. Send `/mybots`
3. Select **Clearxj_bot**
4. Tap **API Token**

Keep this token private — anyone who has it can control your bot.

## 2. Try it on your own computer first
```bash
pip install -r requirements.txt
export BOT_TOKEN="paste_your_token_here"      # on Windows: set BOT_TOKEN=...
python telegram_bot.py
```
Leave the terminal window open — the bot only responds while this is running.
Go mention it in your "shrek" group to test. Press Ctrl+C to stop it.

## 3. Make it run 24/7 (so it works even when your computer is off)
Running it on your laptop only works while your laptop is on and the script
is running. For genuine round-the-clock operation, put it on a small always-on
server instead. A few easy options, roughly cheapest/simplest to most robust:

- **Railway.app or Render.com** — connect a GitHub repo with these files,
  they'll run `python telegram_bot.py` for you continuously. Free tiers exist;
  paid tiers start a few dollars/month. Add `BOT_TOKEN` as an environment
  variable in their dashboard.
- **A cheap VPS** (DigitalOcean, Hetzner, ~$4–6/month) — SSH in, install
  Python, `pip install -r requirements.txt`, then run it in the background
  with something like `nohup python telegram_bot.py &` or, better, set it up
  as a `systemd` service so it restarts automatically if it crashes or the
  server reboots.
- **A Raspberry Pi or always-on home computer** — works too, just less
  reliable than a proper server if your power/internet drops.

## 4. Smarter replies (optional)
Right now the reply is a fixed sentence. To make it generate smarter replies
with Claude, you'd call the Anthropic API from inside `handle_message()` with
the incoming text, and use the response as `reply_text`. Ask me and I can
add that in.

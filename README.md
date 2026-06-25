# 🎨 DALL-E 3 Telegram Bot

Promtdan rasm yaratuvchi Telegram bot.

---

## 🚀 O'rnatish (5 qadam)

### 1. Bot token olish
1. Telegramda [@BotFather](https://t.me/BotFather) ga yozing
2. `/newbot` buyrug'ini yuboring
3. Bot nomini kiriting (masalan: `RasmYaratuvchi`)
4. Username kiriting (masalan: `rasmbot_uz`)
5. **Token**ni ko'chirib oling: `7123456789:AAF...`

### 2. OpenAI API key olish
1. [platform.openai.com](https://platform.openai.com) ga kiring
2. API Keys → Create new secret key
3. Kalitni ko'chirib oling: `sk-proj-...`

### 3. Render.com da deploy (BEPUL)

1. [render.com](https://render.com) ga kiring → GitHub bilan ro'yxatdan o'ting
2. Ushbu fayllarni GitHub repoga yuklang
3. Render da **New → Background Worker** tanlang
4. GitHub reponi ulang
5. Environment Variables ga qo'shing:
   ```
   TELEGRAM_TOKEN  = sizning_telegram_tokeningiz
   OPENAI_API_KEY  = sizning_openai_keyingiz
   ```
6. **Deploy** bosing — tayyor!

### 4. Mahalliy sinab ko'rish (ixtiyoriy)
```bash
pip install -r requirements.txt
export TELEGRAM_TOKEN="sizning_tokeningiz"
export OPENAI_API_KEY="sizning_keyingiz"
python bot.py
```

---

## 🤖 Bot buyruqlari

| Buyruq | Vazifasi |
|--------|---------|
| `/start` | Botni ishga tushirish |
| `/settings` | O'lcham, sifat, uslub sozlash |
| `/help` | Maslahatlar va misollar |
| Har qanday matn | Rasm yaratish |

## ⚙️ Sozlamalar

**O'lcham:**
- Kvadrat 1024×1024 (standart)
- Keng 1792×1024
- Baland 1024×1792

**Sifat:**
- Standard (tezroq, arzonroq)
- HD (yuqori sifat)

**Uslub:**
- Vivid (yorqin, dramatik)
- Natural (tabiiy, realistic)

---

## 💡 Yaxshi prompt misollari

```
A majestic snow leopard on Tian Shan mountains, golden hour, photorealistic, 8K
Samarkand Registan at night, dramatic lighting, architectural photography
A futuristic Tashkent city, cyberpunk style, neon lights, ultra detailed
```

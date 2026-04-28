# Farm AI – Hackathon Demo Guide

## 🚀 Start in 2 Clicks

1. **`install.bat`** — one-time setup (Python + Node packages)
2. **`start.bat`** — launches both servers + opens browser

---

## 🎯 What the App Does

| Feature | Status |
|---|---|
| JWT Login + Register | ✅ Working |
| Demo quick-login (Farmer / Buyer) | ✅ Working |
| Marketplace – All crop categories | ✅ 18 real listings |
| Category filter + search + sort | ✅ Working |
| Add crop listing (60+ crop types) | ✅ Working |
| Shopping cart + qty controls | ✅ Working |
| Razorpay checkout flow | ✅ Demo mode |
| Gemini AI chat (all crops) | ✅ Works with key / demo fallback |
| Gemini Vision (soil/disease) | ✅ Works with key / demo fallback |
| Farmer dashboard + market trends | ✅ Working |
| Profit predictions | ✅ 6 crops |
| Crop guides (6 categories) | ✅ Expandable |
| Order history | ✅ Working |
| Multilingual (12 languages) | ✅ Working |
| Location + climate zone | ✅ Working |

---

## 💳 Demo Login Credentials

| Role | Email | Password |
|---|---|---|
| Farmer (Rajesh Kumar) | rajesh@farmai.in | demo |
| Buyer (Priya Sharma) | priya@agricorp.in | demo |

Or click the **"Farmer Demo"** / **"Buyer Demo"** buttons on the login screen.

---

## 🌾 Crop Categories Supported

| Category | Examples |
|---|---|
| 🌻 Oilseed | Soybean, Mustard, Sunflower, Groundnut, Sesame |
| 🌾 Grain & Pulse | Wheat, Basmati Rice, Maize, Chickpea, Lentil |
| 🥬 Vegetable | Tomato, Onion, Potato, Okra, Cauliflower |
| 🌶️ Spice | Turmeric, Red Chilli, Cumin, Coriander, Ginger |
| 🍎 Fruit | Alphonso Mango, Pomegranate, Banana, Grapes |
| 🪡 Fiber | Cotton, Jute, Hemp, Flax |

---

## 🤖 Getting Real AI (Optional)

1. Go to https://makersuite.google.com/app/apikey → **Get API Key** (free)
2. Edit `backend/.env` → add `GEMINI_API_KEY=AIzaSy...`
3. Restart: `python run.py`

The app works perfectly in **demo mode** without any keys.

---

## 💳 Getting Real Payments (Optional)

1. Create account at https://dashboard.razorpay.com
2. Go to Settings → API Keys → Generate Test Key
3. Edit `backend/.env`:
   ```
   RAZORPAY_KEY_ID=rzp_test_xxx
   RAZORPAY_KEY_SECRET=yyy
   ```
4. Restart backend

---

## 🏆 Hackathon Talking Points

- **Real API integrations**: Gemini AI + Razorpay + JWT
- **6 crop categories**, 18 live listings, 60+ crop types
- **Smart AI fallback** — judges can see it without API keys
- **Multilingual** — 12 Indian languages
- **Mobile responsive** — works on phones
- **Production-ready** — MongoDB-ready, dotenv config, signature verification

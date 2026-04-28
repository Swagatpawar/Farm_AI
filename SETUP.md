# Farm AI - Quick Start Guide

## What's Done ✓

### Backend (Flask)
- [x] Flask app with Blueprint architecture
- [x] 9 Farm API endpoints (CRUD for crops, transactions, users)
- [x] 5 AI Chat endpoints (multilingual support, advice, predictions)
- [x] 3 Vision endpoints (soil analysis, disease detection)
- [x] Multilingual support module (10 Indian languages)
- [x] Crop metadata with 16 crops (images, translations)
- [x] MongoDB integration (5 collections pre-configured)
- [x] Fallback responses for API failures
- [x] Error handling with consistent response format

### Frontend (React)
- [x] React 18 with TypeScript
- [x] LoginScreen component
- [x] Farmer routes (Home, Crops, AI Advisory)
- [x] Buyer routes (Home, Orders, Checkout)
- [x] Responsive design (mobile, tablet, desktop)
- [x] Chatbot UI for multilingual advisory

### Generated Assets
- [x] 16 crop placeholder images (JPEG, 800x600px)
- [x] Crop metadata in 10 languages
- [x] Test suite with 50+ test cases

---

## Immediate Next Steps

### 1. Install & Run (5 minutes)

```bash
# Backend
cd server
pip install -r requirements.txt
# Create .env file with MONGODB_URI and GEMINI_API_KEY
python app.py

# Frontend (new terminal)
npm install
npm run dev
```

### 2. Test Everything (3 minutes)

```bash
# In /server directory
python -m pytest test_api.py -v
```

### 3. Verify Endpoints

```bash
# Check health
curl http://localhost:5000/api/health

# Get supported languages
curl http://localhost:5000/api/ai/supported-languages

# Get all crops
curl http://localhost:5000/api/ai/crops

# Test multilingual chat
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"How to grow mustard?","language":"en"}'
```

### 4. Open Frontend

- Navigate to http://localhost:5173
- Login with demo credentials (or register)
- Test farmer and buyer flows

---

## File Locations

### Backend Files
- `/server/app.py` - Main Flask app
- `/server/blueprints/farm_api.py` - Marketplace (9 endpoints)
- `/server/blueprints/ai_chat.py` - AI Advisory (5 multilingual endpoints)
- `/server/blueprints/vision.py` - Image Analysis (3 endpoints)
- `/server/language_support.py` - Multilingual support (10 languages)
- `/server/image_handler.py` - Crop metadata (16 crops)
- `/server/utils.py` - Shared utilities
- `/server/test_api.py` - Test suite (50+ tests)
- `/server/requirements.txt` - Python dependencies

### Frontend Files
- `/src/components/LoginScreen.tsx` - Authentication
- `/src/components/farmer/` - Farmer dashboard
- `/src/components/buyer/` - Buyer dashboard
- `/src/components/shared/` - Shared components
- `/src/App.tsx` - Main React component
- `/src/store.tsx` - State management
- `/src/types.ts` - TypeScript types

### Generated Assets
- `/public/images/crops/` - 16 crop images (auto-generated)

### Documentation
- `/README.md` - Comprehensive guide
- `/SETUP.md` - This file

---

## Multilingual Support

All API endpoints support 10 Indian languages:
- English (en)
- Hindi (hi)
- Marathi (mr)
- Telugu (te)
- Tamil (ta)
- Kannada (kn)
- Bengali (bn)
- Punjabi (pa)
- Gujarati (gu)
- Urdu (ur)

**Pass language via:**
```json
{
  "message": "query",
  "language": "hi"  // or any supported language code
}
```

---

## API Endpoints Summary

**Marketplace (9 endpoints)**
- GET /api/farm/crops
- POST /api/farm/crops/add
- PUT /api/farm/crops/<crop_id>/update
- POST /api/farm/checkout
- POST /api/farm/users/register
- More...

**AI Chat (5 endpoints)**
- POST /api/ai/chat (multilingual)
- POST /api/ai/advice/oilseeds (multilingual)
- POST /api/ai/predictions (multilingual)
- GET /api/ai/crops (multilingual)
- GET /api/ai/supported-languages

**Vision (3 endpoints)**
- POST /api/vision/soil/analyze
- POST /api/vision/disease/detect
- GET /api/vision/analysis/history/<farmer_id>

---

## Database Setup

### MongoDB Local
```bash
# Install MongoDB
# Start MongoDB service
mongod

# Collections auto-created:
# - farm_users
# - crop_listings
# - transactions
# - chat_history
# - vision_analysis
```

### MongoDB Cloud (Atlas)
```
Update MONGODB_URI in .env:
MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/farm_ai
```

---

## Environment Variables (.env)

```
# MongoDB connection
MONGODB_URI=mongodb://localhost:27017/farm_ai

# Gemini API (get from https://ai.google.dev/)
GEMINI_API_KEY=your_api_key_here

# Flask config
FLASK_ENV=development
PORT=5000
SECRET_KEY=your_secret_key
```

---

## Common Issues & Solutions

### Issue: ModuleNotFoundError
```
Solution: pip install -r server/requirements.txt
```

### Issue: MONGODB_URI not set
```
Solution: Create .env in /server with MONGODB_URI
```

### Issue: Gemini API errors
```
Solution: 
1. Get API key from https://ai.google.dev/
2. Add to .env: GEMINI_API_KEY=your_key
```

### Issue: Port already in use
```
Solution: Change port in app.py or kill existing process
```

### Issue: Crop images not showing
```
Solution: 
cd server
python generate_images.py
```

---

## Deployment Checklist

- [ ] Environment variables set (MongoDB, Gemini, Secret Key)
- [ ] MongoDB configured and running
- [ ] Python dependencies installed
- [ ] Frontend built: `npm run build`
- [ ] Backend requirements installed: `pip install -r requirements.txt`
- [ ] Test suite passes: `pytest test_api.py -v`
- [ ] Crop images verified in `/public/images/crops/`
- [ ] All endpoints tested manually
- [ ] Multilingual support tested
- [ ] Vision endpoints tested with sample images
- [ ] CORS configured (already done for localhost)
- [ ] SSL/HTTPS enabled (for production)
- [ ] Rate limiting implemented
- [ ] Error logging configured

---

## Project Statistics

- **Total Files:** 25+
- **API Endpoints:** 17 (all multilingual)
- **Supported Languages:** 10
- **Crops Supported:** 16
- **Test Cases:** 50+
- **Code Lines:** 5000+
- **Documentation:** Comprehensive

---

## Support Resources

- Gemini API: https://ai.google.dev/
- Flask Docs: https://flask.palletsprojects.com/
- React Docs: https://react.dev/
- MongoDB: https://docs.mongodb.com/
- Tailwind CSS: https://tailwindcss.com/

---

## Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| Frontend | React | 18.3.1 |
| Frontend Build | Vite | 7.2.4 |
| Styling | Tailwind CSS | 4.1.17 |
| Backend | Flask | 3.0.0 |
| AI API | Gemini | 0.3.0 |
| Database | MongoDB | Latest |
| Image Processing | Pillow | 10.0.0 |
| Testing | pytest | Latest |

---

**Status:** READY FOR TESTING & DEPLOYMENT ✓

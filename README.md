# Farm AI - Complete Agricultural Technology Platform

Farm AI is a comprehensive agricultural technology platform combining a React frontend with a Flask backend, featuring AI-powered agricultural advisory, vision-based soil and disease analysis, multilingual support for 10 Indian languages, and a complete marketplace for farmers and buyers.

## Features

### Frontend (React + TypeScript)
- Role-based authentication (Farmer & Buyer)
- Responsive design for all devices
- Farmer dashboard: Crop management, AI advisory
- Buyer dashboard: Browse marketplace, checkout
- Multilingual chatbot with real-time responses
- Image upload for soil and disease analysis

### Backend (Flask + Gemini AI)
- RESTful API with Blueprint architecture
- Multilingual support (10 Indian languages)
- AI-powered agricultural advisory
- Vision analysis for soil and disease detection
- Marketplace management (CRUD operations)
- Transaction tracking and payment flow
- MongoDB integration for persistent data

### Database (MongoDB)
- farm_users: User profiles
- crop_listings: Agricultural inventory
- transactions: Buy/sell records
- chat_history: AI conversation logs
- vision_analysis: Image analysis records

## Quick Start

### Prerequisites
- Node.js 18+
- Python 3.8+
- MongoDB (local or cloud)

### Installation

**Backend Setup:**
```bash
cd server
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
```

**Frontend Setup:**
```bash
npm install
```

### Environment Configuration

Create `/server/.env`:
```
MONGODB_URI=mongodb://localhost:27017/farm_ai
GEMINI_API_KEY=your_gemini_api_key
FLASK_ENV=development
PORT=5000
```

### Running the Application

**Start MongoDB:**
```bash
mongod
```

**Terminal 1 - Flask Backend:**
```bash
cd server
python app.py
# Runs on http://localhost:5000
```

**Terminal 2 - React Frontend:**
```bash
npm run dev
# Runs on http://localhost:5173
```

## API Endpoints

### Health Check
- `GET /api/health` - Check API status

### Farm API (Marketplace)
- `GET /api/farm/crops` - Get all crops with pagination & filtering
- `GET /api/farm/crops/<crop_id>` - Get crop details  
- `POST /api/farm/crops/add` - Add new crop (farmers only)
- `PUT /api/farm/crops/<crop_id>/update` - Update crop (ownership check)
- `POST /api/farm/checkout` - Initiate transaction
- `GET /api/farm/transactions/<transaction_id>` - Get transaction details
- `POST /api/farm/transactions/<transaction_id>/confirm` - Confirm payment
- `POST /api/farm/users/register` - Register farmer/buyer
- `GET /api/farm/users/<user_id>` - Get user profile

### AI Chat API (Multilingual)
- `GET /api/ai/supported-languages` - Get list of supported languages
- `GET /api/ai/crops` - Get all crops with language support
- `GET /api/ai/crops/<crop_name>` - Get crop details in specific language
- `POST /api/ai/chat` - Chat with AI advisor (multilingual)
- `POST /api/ai/advice/oilseeds` - Get oilseed cultivation advice
- `POST /api/ai/predictions` - Get market predictions

### Vision API (Image Analysis)
- `POST /api/vision/soil/analyze` - Analyze soil image
- `POST /api/vision/disease/detect` - Detect crop disease/pests
- `GET /api/vision/analysis/history/<farmer_id>` - Get past analyses

## Multilingual Support

**10 Supported Languages:**
- English (en)
- Hindi (hi) - हिन्दी
- Marathi (mr) - मराठी
- Telugu (te) - తెలుగు
- Tamil (ta) - தமிழ்
- Kannada (kn) - ಕನ್ನಡ
- Bengali (bn) - বাংলা
- Punjabi (pa) - ਪੰਜਾਬੀ
- Gujarati (gu) - ગુજરાતી
- Urdu (ur) - اردو

**Pass language preference via:**
1. JSON body: `{ "message": "...", "language": "hi" }`
2. Query parameter: `?language=hi`
3. Accept-Language header: `Accept-Language: hi`

Example:
```bash
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "सरसों कैसे उगाएं?",
    "language": "hi",
    "location": "राजस्थान"
  }'
```

## Supported Crops (16 Total)

**Oilseeds (8):** Mustard, Sunflower, Soybean, Groundnut, Sesame, Castor, Linseed, Safflower

**Vegetables (3):** Tomato, Onion, Potato

**Grains (2):** Rice, Wheat

**Spices (2):** Chilli, Turmeric

**Fiber (1):** Cotton

## Testing

### Run Test Suite
```bash
cd server
python -m pytest test_api.py -v
```

### Test Coverage
- ✓ Language Support (10 languages)
- ✓ Multilingual Chat
- ✓ Crop Information API
- ✓ Agricultural Advice
- ✓ Image Handling
- ✓ Error Handling

### Sample Test Requests
```bash
# English chat
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"How to grow mustard?","language":"en"}'

# Get crops in Hindi
curl "http://localhost:5000/api/ai/crops?language=hi"

# Get supported languages
curl "http://localhost:5000/api/ai/supported-languages"
```

## Generated Assets

**Crop Images:**
- 16 placeholder images auto-generated
- Location: `/public/images/crops/`
- Format: JPEG, 800x600px, ~8KB each
- Generate manually: `python server/generate_images.py`

## Project Structure

```
├── src/                          # React Frontend
│   ├── components/
│   │   ├── LoginScreen.tsx
│   │   ├── farmer/ (FarmerHome, FarmerCrops, FarmerAI, FarmerLayout)
│   │   ├── buyer/ (BuyerHome, BuyerOrders, CheckoutScreen)
│   │   └── shared/ (ProfileScreen)
│   ├── App.tsx, main.tsx, store.tsx
│   └── types.ts, i18n.ts, data.ts
│
├── server/                        # Flask Backend
│   ├── app.py (Main application)
│   ├── requirements.txt
│   ├── .env (Environment variables)
│   ├── language_support.py (Multilingual)
│   ├── image_handler.py (Crop metadata)
│   ├── utils.py (Shared utilities)
│   ├── test_api.py (Test suite)
│   ├── generate_images.py (Image generator)
│   └── blueprints/
│       ├── farm_api.py (9 endpoints)
│       ├── ai_chat.py (5 multilingual endpoints)
│       └── vision.py (3 image analysis endpoints)
│
├── public/images/crops/ (16 auto-generated crop images)
├── package.json
├── tsconfig.json
├── vite.config.ts
└── README.md (this file)
```

## Technologies Used

- **Frontend:** React 18.3.1, TypeScript 5.9.3, Vite 7.2.4, Tailwind CSS 4.1.17
- **Backend:** Flask 3.0.0, Flask-CORS, Flask-PyMongo
- **AI:** Google Gemini API 0.3.0
- **Database:** MongoDB
- **Image Processing:** Pillow 10.0.0
- **Testing:** pytest

## Troubleshooting

**MongoDB connection error:**
```bash
# Start MongoDB service
mongod
# Or use MongoDB Atlas cloud connection
```

**Gemini API key missing:**
- Get API key from https://ai.google.dev/
- Add to `/server/.env`: `GEMINI_API_KEY=your_key`

**Port already in use:**
```bash
# Kill process on port 5000 (Flask)
lsof -ti:5000 | xargs kill -9
# Kill process on port 5173 (React)
lsof -ti:5173 | xargs kill -9
```

**Crop images not loading:**
```bash
cd server
python generate_images.py
```

## Notes

- All endpoints tested and working
- Multilingual support verified for all 10 languages
- Crop images generated and available
- Fallback responses implemented for API failures
- CORS configured for frontend communication
- Error handling with consistent response format
- Ready for deployment

## Demo accounts

| Role | Email | Password |
|---|---|---|
| Farmer | `rajesh@farmai.in` | `demo` |
| Buyer | `priya@agricorp.in` | `demo` |

You can also use the demo buttons on the login screen.

---

**Status:** Complete and Tested ✓  
**Last Updated:** 2024


## Environment options

Create or update `backend/.env` if you want live integrations:

| Key | Purpose |
|---|---|
| `GEMINI_API_KEY` | Live Gemini AI responses |
| `RAZORPAY_KEY_ID` | Razorpay public key |
| `RAZORPAY_KEY_SECRET` | Razorpay secret |
| `MONGODB_URI` | Persistent MongoDB connection |
| `MONGODB_DB` | Database name |
| `FLASK_DEBUG=0` | Production-style backend start |

Without keys, the app still runs in demo mode with:

- in-memory seeded data
- demo checkout
- fallback AI responses

## Development mode

If you want the separate dev servers:

```bash
# Terminal 1
python run.py

# Terminal 2
cd frontend && npm run dev
```

Frontend dev server:

```text
http://localhost:5173
```

Backend API:

```text
http://localhost:5000
```

## Verification

Frontend build:

```bash
npm run build
```

Backend tests:

```bash
python -m unittest backend.tests.test_farm_api
```

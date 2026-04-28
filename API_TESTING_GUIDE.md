# API Testing Guide - Farm AI

Complete reference for all 17 API endpoints with curl examples and expected responses.

---

## System Endpoints

### Health Check
```bash
curl -X GET http://localhost:5000/api/health
```

**Response (200):**
```json
{
  "status": "healthy",
  "database": "connected",
  "timestamp": "2024-01-01T00:00:00"
}
```

---

## Language Support Endpoints

### Get Supported Languages
```bash
curl -X GET http://localhost:5000/api/ai/supported-languages
```

**Response (200):**
```json
{
  "success": true,
  "languages": [
    {"code": "en", "name": "English", "native_name": "English"},
    {"code": "hi", "name": "Hindi", "native_name": "हिन्दी"},
    {"code": "mr", "name": "Marathi", "native_name": "मराठी"},
    ...
  ],
  "total": 10
}
```

---

## Crop Information Endpoints

### Get All Crops (English)
```bash
curl -X GET "http://localhost:5000/api/ai/crops?language=en"
```

### Get All Crops (Hindi)
```bash
curl -X GET "http://localhost:5000/api/ai/crops?language=hi"
```

### Get Crops by Category
```bash
curl -X GET "http://localhost:5000/api/ai/crops?category=oilseed&language=en"
```

**Response (200):**
```json
{
  "success": true,
  "crops": [
    {
      "name": "Mustard (Sarson)",
      "category": "oilseed",
      "seasons": ["Rabi"],
      "states": ["Rajasthan", "Madhya Pradesh"],
      "yield_per_ha": "12-18 quintals",
      "price_per_quintal": "5700 INR",
      "image_path": "/images/crops/mustard.jpg"
    }
    ...
  ],
  "total": 16,
  "language": "en"
}
```

### Get Specific Crop (English)
```bash
curl -X GET "http://localhost:5000/api/ai/crops/mustard?language=en"
```

### Get Specific Crop (Hindi)
```bash
curl -X GET "http://localhost:5000/api/ai/crops/mustard?language=hi"
```

**Response (200):**
```json
{
  "success": true,
  "crop": {
    "name": "सरसों",
    "description": "सरसों एक महत्वपूर्ण तिलहन फसल है",
    "category": "oilseed",
    "seasons": ["रबी"],
    "yield_per_ha": "12-18 क्विंटल",
    "price_per_quintal": "₹5700",
    "image_path": "/images/crops/mustard.jpg"
  },
  "language": "hi"
}
```

---

## AI Chat Endpoints

### Chat with AI (English)
```bash
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How to grow mustard?",
    "language": "en",
    "location": "Rajasthan",
    "climate_zone": "Arid"
  }'
```

### Chat with AI (Hindi)
```bash
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "सरसों कैसे उगाएं?",
    "language": "hi",
    "location": "राजस्थान",
    "climate_zone": "शुष्क"
  }'
```

### Chat with AI (Marathi)
```bash
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "टमाटर कसे लावायचे?",
    "language": "mr",
    "location": "महाराष्ट्र"
  }'
```

### Chat with AI (Telugu)
```bash
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "సూర్యకాంతి ఎలా పండించాలి?",
    "language": "te"
  }'
```

**Response (200):**
```json
{
  "success": true,
  "message": "How to grow mustard?",
  "response": "Mustard cultivation requires well-drained soil... [full response from Gemini]",
  "language": "en",
  "language_name": "English",
  "timestamp": "2024-01-01T00:00:00.000000"
}
```

---

## Advice Endpoints

### Get Oilseed Advice (English)
```bash
curl -X POST http://localhost:5000/api/ai/advice/oilseeds \
  -H "Content-Type: application/json" \
  -d '{
    "crop": "mustard",
    "location": "Rajasthan",
    "language": "en"
  }'
```

### Get Oilseed Advice with Problem (Hindi)
```bash
curl -X POST http://localhost:5000/api/ai/advice/oilseeds \
  -H "Content-Type: application/json" \
  -d '{
    "crop": "soybean",
    "location": "Madhya Pradesh",
    "language": "hi",
    "problem": "पत्ती पीली पड़ गई है"
  }'
```

**Response (200):**
```json
{
  "success": true,
  "crop": "mustard",
  "language": "en",
  "language_name": "English",
  "advice": "Detailed cultivation guide for mustard in Rajasthan... [full response from Gemini]",
  "timestamp": "2024-01-01T00:00:00.000000"
}
```

### Get Market Predictions (English)
```bash
curl -X POST http://localhost:5000/api/ai/predictions \
  -H "Content-Type: application/json" \
  -d '{
    "crops": ["mustard", "sunflower", "soybean"],
    "location": "India",
    "language": "en"
  }'
```

### Get Market Predictions (Hindi)
```bash
curl -X POST http://localhost:5000/api/ai/predictions \
  -H "Content-Type: application/json" \
  -d '{
    "crops": ["सरसों", "सूरजमुखी"],
    "location": "भारत",
    "language": "hi"
  }'
```

**Response (200):**
```json
{
  "success": true,
  "crops": ["mustard", "sunflower", "soybean"],
  "location": "India",
  "language": "en",
  "language_name": "English",
  "predictions": "Detailed market predictions with price trends... [full response from Gemini]",
  "timestamp": "2024-01-01T00:00:00.000000"
}
```

---

## Marketplace Endpoints

### Get All Crops
```bash
curl -X GET "http://localhost:5000/api/farm/crops?page=1&limit=10&category=oilseed&sort=price"
```

### Get Specific Crop
```bash
curl -X GET "http://localhost:5000/api/farm/crops/507f1f77bcf86cd799439011"
```

### Register User (Farmer)
```bash
curl -X POST http://localhost:5000/api/farm/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "farmer@example.com",
    "password": "secure_password",
    "name": "Rajesh Kumar",
    "role": "farmer",
    "state": "Rajasthan"
  }'
```

### Register User (Buyer)
```bash
curl -X POST http://localhost:5000/api/farm/users/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "buyer@example.com",
    "password": "secure_password",
    "name": "Priya Singh",
    "role": "buyer"
  }'
```

**Response (200):**
```json
{
  "success": true,
  "message": "User registered successfully",
  "user_id": "507f1f77bcf86cd799439011",
  "email": "farmer@example.com",
  "role": "farmer"
}
```

### Get User Profile
```bash
curl -X GET "http://localhost:5000/api/farm/users/507f1f77bcf86cd799439011"
```

### Add Crop (Farmer)
```bash
curl -X POST http://localhost:5000/api/farm/crops/add \
  -H "Content-Type: application/json" \
  -d '{
    "farmer_id": "507f1f77bcf86cd799439011",
    "crop_name": "Mustard",
    "quantity": 100,
    "price_per_unit": 5700,
    "description": "High-quality mustard seeds",
    "state": "Rajasthan"
  }'
```

### Update Crop (Farmer)
```bash
curl -X PUT "http://localhost:5000/api/farm/crops/507f1f77bcf86cd799439012/update" \
  -H "Content-Type: application/json" \
  -d '{
    "farmer_id": "507f1f77bcf86cd799439011",
    "quantity": 50,
    "price_per_unit": 5800,
    "status": "active"
  }'
```

### Checkout
```bash
curl -X POST http://localhost:5000/api/farm/checkout \
  -H "Content-Type: application/json" \
  -d '{
    "buyer_id": "507f1f77bcf86cd799439013",
    "crop_id": "507f1f77bcf86cd799439012",
    "quantity": 10,
    "total_price": 57000
  }'
```

### Get Transaction
```bash
curl -X GET "http://localhost:5000/api/farm/transactions/507f1f77bcf86cd799439014"
```

### Confirm Payment
```bash
curl -X POST "http://localhost:5000/api/farm/transactions/507f1f77bcf86cd799439014/confirm" \
  -H "Content-Type: application/json" \
  -d '{
    "payment_method": "bank_transfer",
    "transaction_reference": "TXN20240101001"
  }'
```

---

## Vision Analysis Endpoints

### Soil Analysis (Upload Image)
```bash
curl -X POST http://localhost:5000/api/vision/soil/analyze \
  -F "image=@/path/to/soil_image.jpg" \
  -F "farmer_id=507f1f77bcf86cd799439011" \
  -F "location=Rajasthan" \
  -F "language=en"
```

### Disease Detection (Upload Image)
```bash
curl -X POST http://localhost:5000/api/vision/disease/detect \
  -F "image=@/path/to/crop_leaf.jpg" \
  -F "crop_name=mustard" \
  -F "farmer_id=507f1f77bcf86cd799439011" \
  -F "language=hi"
```

**Response (200):**
```json
{
  "success": true,
  "analysis_type": "soil",
  "analysis": "The soil appears to be well-drained with good texture... [detailed analysis]",
  "language": "en",
  "recommendations": ["Apply NPK 20:60:40", "Ensure proper irrigation"],
  "timestamp": "2024-01-01T00:00:00.000000"
}
```

### Get Vision Analysis History
```bash
curl -X GET "http://localhost:5000/api/vision/analysis/history/507f1f77bcf86cd799439011"
```

**Response (200):**
```json
{
  "success": true,
  "farmer_id": "507f1f77bcf86cd799439011",
  "analyses": [
    {
      "id": "507f1f77bcf86cd799439015",
      "type": "soil",
      "analysis": "...",
      "created_at": "2024-01-01T00:00:00"
    },
    ...
  ],
  "total": 5
}
```

---

## Error Response Examples

### Missing Required Field (400)
```bash
curl -X POST http://localhost:5000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{"language": "en"}'
```

**Response (400):**
```json
{
  "success": false,
  "error": "Message required",
  "error_code": "MISSING_MESSAGE",
  "timestamp": "2024-01-01T00:00:00"
}
```

### Invalid Crop (404)
```bash
curl -X GET "http://localhost:5000/api/ai/crops/invalid_crop"
```

**Response (404):**
```json
{
  "success": false,
  "error": "Crop not found",
  "error_code": "CROP_NOT_FOUND",
  "timestamp": "2024-01-01T00:00:00"
}
```

### Invalid ObjectId (400)
```bash
curl -X GET "http://localhost:5000/api/farm/crops/invalid_id"
```

**Response (400):**
```json
{
  "success": false,
  "error": "Invalid ID format",
  "error_code": "INVALID_ID",
  "timestamp": "2024-01-01T00:00:00"
}
```

### Server Error (500)
```json
{
  "success": false,
  "error": "Internal server error",
  "error_code": "SERVER_ERROR",
  "timestamp": "2024-01-01T00:00:00"
}
```

---

## Testing with Different Languages

### Test All 10 Languages

**English (en):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"How to grow mustard?","language":"en"}'
```

**Hindi (hi):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"सरसों कैसे उगाएं?","language":"hi"}'
```

**Marathi (mr):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"सरसों कसे लावायचे?","language":"mr"}'
```

**Telugu (te):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"సరసం ఎలా పండించాలి?","language":"te"}'
```

**Tamil (ta):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"கடுகை எப்படி வளர்ப்பது?","language":"ta"}'
```

**Kannada (kn):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"ಸರಸೋ ಹೇಗೆ ಬೆಳೆಸುವುದು?","language":"kn"}'
```

**Bengali (bn):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"সরিষা কিভাবে চাষ করতে হয়?","language":"bn"}'
```

**Punjabi (pa):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"ਰਾਈ ਦੀ ਖੇਤੀ ਕਿਵੇਂ ਕਰੀਏ?","language":"pa"}'
```

**Gujarati (gu):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"મસતો કેવી રીતે ઉગાવવો?","language":"gu"}'
```

**Urdu (ur):**
```bash
curl -X POST http://localhost:5000/api/ai/chat -H "Content-Type: application/json" -d '{"message":"سرسوں کی کاشت کیسے کریں؟","language":"ur"}'
```

---

## PowerShell Testing Script

Save as `test_api.ps1`:

```powershell
$baseUrl = "http://localhost:5000/api"

# Test health check
Write-Host "Testing Health Check..." -ForegroundColor Green
Invoke-WebRequest -Uri "$baseUrl/health" -Method Get | Select-Object StatusCode, Content

# Test supported languages
Write-Host "Testing Supported Languages..." -ForegroundColor Green
Invoke-WebRequest -Uri "$baseUrl/ai/supported-languages" -Method Get | Select-Object StatusCode, Content

# Test crops
Write-Host "Testing Crops (English)..." -ForegroundColor Green
Invoke-WebRequest -Uri "$baseUrl/ai/crops?language=en" -Method Get | Select-Object StatusCode

# Test chat
Write-Host "Testing Chat (English)..." -ForegroundColor Green
$body = @{
    message = "How to grow mustard?"
    language = "en"
} | ConvertTo-Json

Invoke-WebRequest -Uri "$baseUrl/ai/chat" -Method Post -Body $body -ContentType "application/json"
```

Run with: `powershell -ExecutionPolicy Bypass -File test_api.ps1`

---

## Notes

- All timestamps are in UTC ISO format
- All IDs are MongoDB ObjectIds (24 hex characters)
- All prices are in Indian Rupees (INR)
- Language parameter is case-sensitive (use lowercase: 'en', 'hi', etc.)
- Image uploads limited to 16MB
- All responses include success/error flag and timestamp

---

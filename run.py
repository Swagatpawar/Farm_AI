"""
Farm AI – Backend Entry Point
Run from the project root:
    python run.py
"""
import os
import sys

# ── Ensure project root is on Python path ─────────────────────────────
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

# ── Load .env FIRST ────────────────────────────────────────────────────
try:
    from dotenv import load_dotenv
    _env_file = os.path.join(ROOT, "backend", ".env")
    if os.path.exists(_env_file):
        load_dotenv(_env_file, override=True)
        print(f"[ENV] Loaded {_env_file}")
    else:
        print("[ENV] No backend/.env found — using system environment variables")
except ImportError:
    print("[ENV] python-dotenv not installed — run: pip install python-dotenv")

# ── Import app after env is loaded ─────────────────────────────────────
from backend.app import create_app  # noqa: E402

app = create_app()

if __name__ == "__main__":
    port  = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "1") != "0"

    # Trigger AI + Payment init for startup status
    from backend.ai_service import ai_service
    from backend.payment_service import razorpay_service

    ai_service.grok._ensure()
    ai_service.gemini._ensure()

    grok_ok   = ai_service.grok.available
    gemini_ok = ai_service.gemini.available

    print()
    print("=" * 62)
    print("  🌾  Farm AI Backend  —  Ready!")
    print("=" * 62)
    print(f"  API URL   : http://127.0.0.1:{port}/api/farm/ai/chat")
    print(f"  Health    : http://127.0.0.1:{port}/api/health")
    print(f"  MongoDB   : {'Atlas DB' if os.getenv('MONGODB_URI') else 'In-memory mock (demo)'}")
    print(f"  Grok AI   : {'✅  grok-3-mini / grok-beta' if grok_ok else '❌  XAI_API_KEY not set'}")
    print(f"  Gemini AI : {'✅  gemini-1.5-flash (fallback)' if gemini_ok else '⚠️   not configured (optional)'}")
    print(f"  Razorpay  : {'✅  ' + razorpay_service.mode if razorpay_service.is_live else '⚠️   Demo mode'}")
    print(f"  Debug     : {'ON' if debug else 'OFF'}")
    print("=" * 62)
    print()
    print("  Frontend dev server: cd frontend && npm run dev")
    print("  AI chat endpoint   : POST /api/farm/ai/chat")
    print()

    app.run(host="0.0.0.0", port=port, debug=debug, use_reloader=False)

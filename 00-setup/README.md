# Setup: Gemini API check

Before the codelabs I set up a Gemini API key in Google AI Studio and checked it with `test_gemini.py`, a one-call test using the `google-genai` SDK.

```powershell
pip install -U google-genai
setx GEMINI_API_KEY "your-key"
python test_gemini.py
```

A one-sentence reply means the key works. The key stays in an environment variable and is never committed.

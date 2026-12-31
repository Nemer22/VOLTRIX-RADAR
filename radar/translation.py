"""Free, best-effort English-to-Arabic translation for Telegram reports."""
import httpx

ENDPOINT = "https://translate.googleapis.com/translate_a/single"

def translate_to_arabic(value):
    text = (value or "").strip()
    if not text:
        return text
    try:
        response = httpx.get(
            ENDPOINT,
            params={"client": "gtx", "sl": "auto", "tl": "ar", "dt": "t", "q": text[:1800]},
            timeout=12,
            headers={"User-Agent": "VOLTRIX-RADAR/1.0"},
        )
        response.raise_for_status()
        data = response.json()
        translated = "".join(part[0] for part in data[0] if part and part[0])
        return translated.strip() or text
    except Exception:
        # Never discard a report when the free translation endpoint is unavailable.
        return text

def translate_item(item):
    translated = dict(item)
    translated["title"] = translate_to_arabic(item.get("title", ""))
    translated["summary"] = translate_to_arabic(item.get("summary", ""))
    return translated

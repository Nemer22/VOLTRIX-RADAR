"""Arabic-first Telegram formatting."""
from html import escape

LABELS = {
    "airdrop":"إيردروب / مكافآت", "testnet":"شبكة اختبار", "listing":"إدراج عملة",
    "funding":"تمويل واستثمار", "security":"أمن وتحذيرات", "ton":"TON وTelegram",
    "defi":"التمويل اللامركزي DeFi", "new_project":"مشروع أو إطلاق جديد",
    "news":"أخبار كريبتو", "ethereum":"Ethereum", "solana":"Solana",
    "base":"Base", "bitcoin":"Bitcoin", "builders":"نشاط المطورين",
    "nft_gaming":"NFT وألعاب Web3", "infrastructure":"بنية تحتية وطبقات بلوكشين"
}

def format_item(item):
    category = LABELS.get(item["category"], item["category"])
    title = escape(item["title"])
    source = escape(item["source"])
    url = escape(item["url"], quote=True)
    summary = escape((item.get("summary") or "لا يتوفر ملخص كافٍ؛ افتح المصدر للتحقق.")[:550])
    published = escape(item.get("published") or "غير محدد")
    confidence = escape(item["confidence"])
    return (f"🛰️ <b>VOLTRIX RADAR</b>\n<b>{title}</b>\n\n"
            f"🏷️ التصنيف: {escape(category)}\n"
            f"📰 المصدر: {source}\n📅 التاريخ: {published}\n"
            f"🔎 حالة المصدر: {confidence}\n\n{summary}\n\n"
            f"🔗 <a href=\"{url}\">فتح المصدر الأصلي</a>\n"
            "⚠️ تصنيف المصدر لا يعني أن كل ادعاءات الخبر مؤكدة. تحقق من التفاصيل قبل النشر.")

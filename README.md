<div dir="rtl">

# دیتاچک: سوشال لیسنینگ فارسی و API داده اینستاگرام و تلگرام

[دیتاچک](https://datacheck.ir/) گفت‌وگوهای عمومی فارسی درباره برندها را از ۱۰ منبع جمع و تحلیل می‌کند، داده عمومی اینستاگرام و تلگرام را از طریق API می‌فروشد و می‌سنجد ChatGPT، Claude و Gemini چقدر از یک برند نام می‌برند. این مخزن راهنمای سرویس‌ها و دو نمونه‌کد پایتون دارد.

## سرویس‌ها

| سرویس | کاربرد | قیمت | راهنما |
|---|---|---|---|
| [سوشال لیسنینگ](https://datacheck.ir/social-listening) | پایش برند و رقبا، هشدار بحران، سنجش کمپین | پکیج شروع ۲٬۰۱۵٬۰۰۰ تومان برای ۳۰ روز | [docs/social-listening.md](docs/social-listening.md) |
| [API اینستاگرام و تلگرام](https://datacheck.ir/api) | نرخ تعامل، پروفایل، پست، کامنت و جست‌وجو با خروجی JSON | از ۲٬۰۰۰ تومان برای هر پیج | [docs/instagram-telegram-api.md](docs/instagram-telegram-api.md) |
| [سهم برند در هوش مصنوعی](https://datacheck.ir/share-of-ai) | درصد پاسخ‌هایی که نام برند در آن‌ها آمده | ۲۵٬۲۰۰ تومان برای هر دوره پیش‌فرض | [docs/share-of-ai.md](docs/share-of-ai.md) |
| [دیجیتال مارکتینگ](https://datacheck.ir/digital-marketing) | تولید محتوا، سایت، سئو، ادمینی، ویدیو و هویت بصری | از ۱٬۵۰۰٬۰۰۰ تومان | [docs/digital-marketing.md](docs/digital-marketing.md) |

قیمت‌ها از سایت در ۲۲ آذر ۱۴۰۵ برداشته شده‌اند. قیمت روز را در [datacheck.ir](https://datacheck.ir/) ببینید.

## نمونه‌کدها

هر دو فایل با پایتون ۳ و بدون نصب کتابخانه اجرا می‌شوند و به کلید API نیاز ندارند.

- [`examples/engagement_rate.py`](examples/engagement_rate.py) نرخ تعامل یک پیج اینستاگرام را از روی لایک، کامنت و فالوور حساب می‌کند و پست‌های سنجاق‌شده را کنار می‌گذارد.
- [`examples/normalize_persian.py`](examples/normalize_persian.py) «ي» و «ك» عربی، نیم‌فاصله و فاصله‌های اضافه را یکدست می‌کند تا «قیمت‌ها» و «قیمتها» یک کلمه حساب شوند.

</div>

```bash
python3 examples/engagement_rate.py
python3 examples/normalize_persian.py
```

<div dir="rtl">

## برای مطالعه بیشتر

- [نرخ تعامل اینستاگرام چیست و چطور حساب می‌شود؟](https://datacheck.ir/blog/instagram-engagement-rate)
- [تحلیل احساسات متن فارسی](https://datacheck.ir/blog/persian-sentiment-analysis)
- [راه‌اندازی پروژه سوشال لیسنینگ](https://datacheck.ir/blog/social-listening-project-setup)

## سفارش و تماس

سوشال لیسنینگ، API و سهم برند: ۰۹۱۰۹۲۶۲۰۸۸ (تماس یا پیامک). دیجیتال مارکتینگ: ۰۹۱۳۴۶۳۸۴۸۱. راه‌های دیگر در [صفحه تماس](https://datacheck.ir/contact) آمده است.

</div>

## In English

[DataCheck](https://datacheck.ir/) is a Persian-language social listening service. It collects public posts and comments from Instagram, X, Telegram, YouTube, LinkedIn, NiniSite, news sites, Google Trends, Torob and Divar, then labels them by sentiment, emotion, topic and intent. It also sells eight JSON APIs for public Instagram and Telegram data, and measures how often ChatGPT, Claude and Gemini name a brand. The two Python examples here run without an API key.

DataCheck is an independent service and is not affiliated with Instagram, Meta or Telegram.

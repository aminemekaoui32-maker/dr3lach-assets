# dr3lach-assets

## tv-tax-video: علاش كتخلص التلفازة مع الضو؟

- الفيديو: `output/tv_tax.mp4` (1920x1080، الصوت بوحدو بلا موسيقى).
- الريل / Short: `output/tv_tax_reel.mp4` (1080x1920، ‏66 ثانية).
- الـ thumbnail: `output/thumbnail-9x16.jpg`.

| ملف | شنو فيه |
|---|---|
| `output/script.txt` | السكريبت الأصلي |
| `output/voice_raw.wav`, `output/voice.wav` | الصوت قبل وبعد الـ enhance (`voice_chain.txt` = السلسلة) |
| `output/timeline.json`, `output/words.json` | التوقيت ديال الجمل والكلمات |
| `output/my_images.txt`, `output/credits.txt` | الصور ديالي، والمصادر والرخص |
| `output/frames/` | frames ديال التحقق |

إعادة البناء (بالترتيب):

    python3 src/tts.py            # GOOGLE_API_KEY
    python3 src/voice.py
    python3 src/align.py          # torch + torchaudio 2.6
    python3 src/timeline.py
    python3 src/search.py && python3 src/fetch_footage.py   # PIXABAY_API_KEY
    python3 src/prep_images.py && python3 src/build_index.py && python3 src/mix.py
    npx hyperframes render -o output/tv_tax_render.mp4 --fps 30 --quality high
    src/finish.sh

الصوت بوحدو والريل:

    python3 src/voice_only.py output/voice.wav output/voice_only.wav 242.5
    python3 src/reel_footage.py && python3 src/build_reel.py
    npx hyperframes render -c reel.html -o output/reel_render.mp4 --fps 30 --quality high

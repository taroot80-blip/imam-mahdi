#!/usr/bin/env python3
"""يهيّئ مشروع Gradle للمستور: الأيقونات وشريط التلفاز والنصوص من المستودع، ونسخ تطبيق الويب إلى assets/www.
نفس ما يفعله android/build_android.py، لكن البناء هنا بـ Gradle حتى تدخل مكتبة إعلانات Google."""
import pathlib, shutil
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent          # android/gradle
REPO = HERE.parent.parent
MAIN = HERE / 'app/src/main'
NAME = 'المستور'
WEB = ['index.html','privacy.html','manifest.webmanifest','icon-192.png','icon-512.png','js','data','assets','fonts','css']
for d in ['res', 'assets']:
    if (MAIN / d).exists(): shutil.rmtree(MAIN / d)
R = MAIN / 'res'
for p in ['values','drawable-nodpi','mipmap-anydpi-v26','mipmap-xxxhdpi']: (R / p).mkdir(parents=True)
ic = Image.open(REPO / 'icon-512.png').convert('RGBA')
for d, sz in [('drawable-xhdpi',(320,180)),('drawable-xxxhdpi',(640,360))]:
    (R / d).mkdir(parents=True, exist_ok=True)
    Image.open(HERE.parent / 'tv_banner.png').convert('RGB').resize(sz, Image.LANCZOS).save(R / d / 'tv_banner.png')
ic.resize((192,192)).save(R / 'mipmap-xxxhdpi/ic_launcher.png')
fg = Image.new('RGBA',(432,432),(0,0,0,0)); fg.paste(ic.resize((280,280)),(76,76)); fg.save(R / 'drawable-nodpi/ic_fg.png')
(R / 'mipmap-anydpi-v26/ic_launcher.xml').write_text('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/ic_bg"/><foreground android:drawable="@drawable/ic_fg"/></adaptive-icon>\n')
(R / 'values/strings.xml').write_text(f'<?xml version="1.0" encoding="utf-8"?>\n<resources><string name="app_name">{NAME}</string><color name="ic_bg">#0B0805</color></resources>\n', encoding='utf-8')
(R / 'values/styles.xml').write_text('<?xml version="1.0" encoding="utf-8"?>\n<resources><style name="AppTheme" parent="android:Theme.Material.NoActionBar"><item name="android:windowBackground">#0B0805</item><item name="android:colorAccent">#F2B632</item><item name="android:statusBarColor">#0B0805</item><item name="android:navigationBarColor">#0B0805</item></style></resources>\n')
www = MAIN / 'assets/www'; www.mkdir(parents=True)
for n in WEB:
    s = REPO / n
    if s.is_dir(): shutil.copytree(s, www / n)
    else: shutil.copy(s, www / n)
print('assets:', sum(1 for f in www.rglob('*') if f.is_file()))

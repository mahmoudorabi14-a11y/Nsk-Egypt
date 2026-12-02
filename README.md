# NSK Bearings - Android App

داش بورد NSK Ball Bearings متغلّف كتطبيق أندرويد (Capacitor). بيشتغل بدون إنترنت.

## الهيكل
```
www/index.html                  الداش بورد (ده الملف اللي بتعدّل فيه)
capacitor.config.json           إعدادات التطبيق (الاسم، الألوان، شاشة البداية)
package.json                    رقم الإصدار + المكتبات
scripts/make_icons.py           بيولّد الأيقونة وشاشة البداية وقت البناء
.github/workflows/build-apk.yml البناء والتوقيع والنشر التلقائي
```

## التحديث
1. عدّل `www/index.html` (Edit ثم Commit changes).
2. البناء بيشتغل لوحده (حوالي 5 دقايق). متابعته من تبويب **Actions**.
3. الـ APK بيظهر في تبويب **Releases** (يمين صفحة الـ repo) باسم `NSK-Bearings-vX.Y.Z.apk`، نزّله وثبّته مباشرة.

## رقم الإصدار
- `version` في `package.json` هو رقم الإصدار الظاهر (مثلاً 1.1.0)، وبيتغيّر بإيدك للتغييرات الكبيرة.
- رقم البناء (versionCode) بيزيد لوحده مع كل تشغيل، فأندرويد بيقبل التحديث فوق القديم.

## التوقيع
- من غير إعداد: كل بناء بيتوقّع بمفتاح مؤقت، فلازم تمسح النسخة القديمة قبل تثبيت الجديدة.
- للتحديث فوق القديم: أضف السرّين `KEYSTORE_B64` و`KEYSTORE_PASSWORD` من Settings ثم Secrets and variables ثم Actions.
- مهم: اجعل الـ repo **Private** (Settings ثم آخر الصفحة ثم Change visibility) لأن بيانات الداش بورد جوه `index.html`.

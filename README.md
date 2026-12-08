# مكتبة onconlp للغة APL

مكتبة onconlp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `onconlp`.

## التثبيت

```
عمار مكتبة تحميل onconlp
```

أو من داخل مشروعك:

```apl
استورد onconlp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `onconlp`، فلازم تكون متسطبة:

```
pip install onconlp
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 12، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونكونلب_كور_بروسيسينج_نتيجة` | `onconlp.core.ProcessingResult` | دالة |
| `ونكونلب_كور_حمّل_ونكولوجي_فوكابولاري` | `onconlp.core.load_oncology_vocabulary` | دالة |
| `ونكونلب_كور_فاليدات_تنم_ستاجينج` | `onconlp.core.validate_tnm_staging` | دالة |
| `ونكونلب_كور_ونكولوجي_اناليزير` | `onconlp.core.OncologyAnalyzer` | دالة |
| `ونكونلب_كور_ونكولوجي_اناليزير_اناليز_كلينيكال_ريبورت` | `onconlp.core.OncologyAnalyzer.analyze_clinical_report` | دالة |
| `ونكونلب_كور_ونكولوجي_نص_بروسيسور` | `onconlp.core.OncologyTextProcessor` | دالة |
| `ونكونلب_كور_ونكولوجي_نص_بروسيسور_باتش_بروسيس` | `onconlp.core.OncologyTextProcessor.batch_process` | دالة |
| `ونكونلب_كور_ونكولوجي_نص_بروسيسور_بروسيس` | `onconlp.core.OncologyTextProcessor.process` | دالة |
| `ونكونلب_كور_ونكولوجي_نص_بروسيسور_بريبروسيس_نص` | `onconlp.core.OncologyTextProcessor.preprocess_text` | دالة |
| `ونكونلب_كور_ونكولوجي_نص_بروسيسور_يكستراكت_بيوماركيرس` | `onconlp.core.OncologyTextProcessor.extract_biomarkers` | دالة |
| `ونكونلب_كور_ونكولوجي_نص_بروسيسور_يكستراكت_ستاجينج_معلومات` | `onconlp.core.OncologyTextProcessor.extract_staging_info` | دالة |
| `ونكونلب_كور_ونكولوجي_نص_بروسيسور_يكستراكت_كانسير_نوع` | `onconlp.core.OncologyTextProcessor.extract_cancer_type` | دالة |
| `ونكونلب_بروجيكت_NAME` | `onconlp.PROJECT_NAME` | ثابت |
| `ونكونلب_بروجيكت_ستاتوس` | `onconlp.PROJECT_STATUS` | ثابت |

# مستودعات GitHub المرشحة لمشروع OntoCash & Zakat

تم التنقيب بتاريخ 21 ديسمبر 2026. الترشيحات مرتبة حسب الأولوية للاستخدام في النظام.

## 1. أنطولوجيات مالية ومحاسبية خفيفة

### أ. edmcouncil/fibo
- **الرابط**: https://github.com/edmcouncil/fibo
- **الرخصة**: MIT
- **الوصف**: Financial Industry Business Ontology – المعيار الأكثر اكتمالاً في الصناعة المالية (OWL).
- **ما سنقتبسه**: مفاهيم Asset, Liability, Ownership, Cash Flow, Currency. نستخدم فقط الوحدات الخفيفة (FND) ونحولها إلى YAML/JSON الخاص بنا.
- **كيفية الدمج**: نستورد التعريفات الأساسية كمرجع، ثم نبسطها في `ontology/ontocash-core.yaml` لتناسب حجم المؤسسات الصغيرة/المتوسطة وحساب الزكاة.

### ب. sflinter/personal-finance-ontology
- **الرابط**: https://github.com/sflinter/personal-finance-ontology
- **الرخصة**: MIT
- **الوصف**: RDF vocabulary خفيف يمتد schema.org مع دعم double-entry bookkeeping.
- **ما سنقتبسه**: هيكل Account, Transaction, LineItem, Holding.
- **كيفية الدمج**: نستخدمه كنموذج للـ Transaction و Account داخل الأنطولوجيا الخاصة بنا، ونربطه بسهولة بـ Notion databases.

## 2. أدوات Python للربط مع Notion API

### أ. ramnes/notion-sdk-py (notion-client)
- **الرابط**: https://github.com/ramnes/notion-sdk-py
- **الرخصة**: MIT
- **الوصف**: العميل الرسمي تقريباً لـ Notion API في Python (sync + async).
- **ما سنقتبسه**: Client كامل لقراءة/كتابة Databases و Pages.
- **كيفية الدمج**: الأساس لكل سكربتات السحب والتحديث. نبني طبقة فوقه تحول بيانات Notion إلى كائنات الأنطولوجيا.

### ب. lolipopshock/notion-df
- **الرابط**: https://github.com/lolipopshock/notion-df
- **الرخصة**: (تحقق من الريبو – عادة MIT أو مشابهة)
- **الوصف**: تحويل سلس بين Notion Database و pandas DataFrame.
- **ما سنقتبسه**: `pd.read_notion()` و `df.to_notion()`.
- **كيفية الدمج**: مثالي لتصدير الجداول المالية إلى CSV وتحليل التدفقات الأسبوعية بسرعة.

### ج. ultimate-notion/ultimate-notion
- **الرابط**: https://github.com/ultimate-notion/ultimate-notion
- **الرخصة**: MIT
- **الوصف**: عميل Python عالي المستوى فوق notion-sdk-py مع دعم pandas/Polars وتصدير Markdown.
- **ما سنقتبسه**: واجهة أنظف للـ CRUD وتصدير التقارير.

## 3. مكتبات حساب الزكاة وتحليل التدفق النقدي

### أ. vzool/zakat
- **الرابط**: https://github.com/vzool/zakat
- **الرخصة**: MIT
- **الوصف**: مكتبة Python كاملة لإدارة مالية إسلامية مع حساب الزكاة (Nisab + Haul).
- **ما سنقتبسه**: منطق حساب الزكاة على المعاملات، دعم الـ Ledger.
- **كيفية الدمج**: ندمجها كـ Traitement core بعد تحويل بيانات Notion إلى نموذجها، ثم نعيد النتائج إلى Notion.

### ب. IRedDragonICY/zakatrs (مع bindings بايثون)
- **الرابط**: https://github.com/IRedDragonICY/zakatrs
- **الرخصة**: MIT
- **الوصف**: مكتبة Rust دقيقة مع bindings لـ Python و JS. تدعم Business, Gold/Silver, Stocks, Crypto, Income حسب المذاهب.
- **ما سنقتبسه**: حساب دقيق للزكاة التجارية (عروض التجارة) مع دعم المحافظ.
- **كيفية الدمج**: نستخدمها للحسابات الحساسة (خاصة الشركات) عبر `pip install zakatrs`، ثم نغلف النتائج في كائنات الأنطولوجيا.

### ج. مشاريع إضافية مفيدة
- **lionbytes/zakalc**: حاسبة JS بسيطة للزكاة على الأصول السائلة (مرجع سريع).
- **ibrahim-lahribli/zakat-calculations**: محرك TypeScript حسب المذهب المالكي (مفيد إذا احتجنا قواعد محددة).

---

## هيكل المشروع (منفّذ)

```
ontocash-zakat/
├── ontology/
│   ├── ontocash-config.yaml   # المرجع الرسمي v1.0.0
│   └── ontocash-core.yaml
├── src/
│   ├── notion/
│   ├── models/
│   ├── zakat/
│   └── pipeline/
├── scripts/
├── data/weekly/
├── .github/workflows/
├── config/
└── docs/
```

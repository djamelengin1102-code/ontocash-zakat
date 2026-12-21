# OntoCash & Zakat

نظام مالي يعتمد على **الأنطولوجيا المجالية** (Input → Traitement → Output) لربط Notion بمراقبة التدفقات النقدية الأسبوعية وحساب زكاة المؤسسات سنوياً.

## Notion Workspace

تم إنشاء الصفحة الرئيسية والجداول التالية تلقائياً:

- **[OntoCash & Zakat](https://app.notion.com/p/43d289e4172681a8a34dd3fc2fbfe96e)** (الصفحة الأم)
  - Assets
  - Cash Flows Weekly
  - Liabilities
  - Zakat Assessments

## الهيكل

```
ontocash-zakat/
├── ontology/ontocash-core.yaml
├── src/
│   ├── notion/     # Notion API layer
│   ├── models/     # Pydantic models from ontology
│   ├── zakat/      # Zakat calculator
│   └── pipeline/   # Weekly + Annual pipelines
├── scripts/
├── config/
└── docs/
```

## التثبيت

```bash
pip install -r requirements.txt
# أو
pip install -e .
```

## الرخصة

MIT

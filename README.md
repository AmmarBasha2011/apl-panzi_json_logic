# مكتبة panzi_json_logic للغة APL

مكتبة json_logic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json_logic`.

## التثبيت

```
عمار مكتبة تحميل panzi_json_logic
```

أو من داخل مشروعك:

```apl
استورد json_logic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json_logic`، فلازم تكون متسطبة:

```
pip install panzi-json-logic
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 39، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_لوجيك_ابلي_ابلي` | `json_logic.apply.apply` | دالة |
| `جسون_لوجيك_بويلتينس_إلى_رقم` | `json_logic.builtins.to_number` | دالة |
| `جسون_لوجيك_بويلتينس_إلى_منطقي` | `json_logic.builtins.to_bool` | دالة |
| `جسون_لوجيك_بويلتينس_إلى_نص` | `json_logic.builtins.to_string` | دالة |
| `جسون_لوجيك_بويلتينس_جريتير_ثان` | `json_logic.builtins.greater_than` | دالة |
| `جسون_لوجيك_بويلتينس_جريتير_ثان_ور_يكوال` | `json_logic.builtins.greater_than_or_equal` | دالة |
| `جسون_لوجيك_بويلتينس_جسون_افتراضي` | `json_logic.builtins.json_default` | دالة |
| `جسون_لوجيك_بويلتينس_ليس_ثان` | `json_logic.builtins.less_than` | دالة |
| `جسون_لوجيك_بويلتينس_ليس_ثان_ور_يكوال` | `json_logic.builtins.less_than_or_equal` | دالة |
| `جسون_لوجيك_بويلتينس_نوت` | `json_logic.builtins.not_` | دالة |
| `جسون_لوجيك_بويلتينس_وب_أضف` | `json_logic.builtins.op_add` | دالة |
| `جسون_لوجيك_بويلتينس_وب_جريتير_ثان` | `json_logic.builtins.op_greater_than` | دالة |
| `جسون_لوجيك_بويلتينس_وب_جريتير_ثان_ور_يكوال` | `json_logic.builtins.op_greater_than_or_equal` | دالة |
| `جسون_لوجيك_بويلتينس_وب_سجل` | `json_logic.builtins.op_log` | دالة |
| `جسون_لوجيك_بويلتينس_وب_سوبستر` | `json_logic.builtins.op_substr` | دالة |
| `جسون_لوجيك_بويلتينس_وب_سوبستر_وتف_16` | `json_logic.builtins.op_substr_utf16` | دالة |
| `جسون_لوجيك_بويلتينس_وب_فار` | `json_logic.builtins.op_var` | دالة |
| `جسون_لوجيك_بويلتينس_وب_ليس_ثان` | `json_logic.builtins.op_less_than` | دالة |
| `جسون_لوجيك_بويلتينس_وب_ليس_ثان_ور_يكوال` | `json_logic.builtins.op_less_than_or_equal` | دالة |
| `جسون_لوجيك_بويلتينس_وب_مول` | `json_logic.builtins.op_mul` | دالة |
| `جسون_لوجيك_بويلتينس_وب_ميرج` | `json_logic.builtins.op_merge` | دالة |
| `جسون_لوجيك_بويلتينس_وب_ميسينج` | `json_logic.builtins.op_missing` | دالة |
| `جسون_لوجيك_بويلتينس_وب_ميسينج_سوم` | `json_logic.builtins.op_missing_some` | دالة |
| `جسون_لوجيك_بويلتينس_وب_يكوالس` | `json_logic.builtins.op_equals` | دالة |
| `جسون_لوجيك_بويلتينس_وب_ين` | `json_logic.builtins.op_in` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_ابلي_ابلي` | `json_logic.cert_logic.apply.apply` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_إلى_صحيح` | `json_logic.cert_logic.builtins.to_int` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_إلى_منطقي` | `json_logic.cert_logic.builtins.to_bool` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_بارس_وقت` | `json_logic.cert_logic.builtins.parse_time` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_نوت` | `json_logic.cert_logic.builtins.not_` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_أضف` | `json_logic.cert_logic.builtins.op_add` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_بعد` | `json_logic.cert_logic.builtins.op_after` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_زائد_وقت` | `json_logic.cert_logic.builtins.op_plus_time` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_قبل` | `json_logic.cert_logic.builtins.op_before` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_نوت_بعد` | `json_logic.cert_logic.builtins.op_not_after` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_نوت_قبل` | `json_logic.cert_logic.builtins.op_not_before` | دالة |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وب_يكستراكت_فروم_وفسي` | `json_logic.cert_logic.builtins.op_extract_from_uvci` | دالة |
| `جسون_لوجيك_يكستراس_توافيق` | `json_logic.extras.combinations` | دالة |
| `جسون_لوجيك_يكستراس_وب_وقت_سينك` | `json_logic.extras.op_time_since` | دالة |
| `جسون_لوجيك_بويلتينس_NAN` | `json_logic.builtins.NAN` | ثابت |
| `جسون_لوجيك_سيرت_لوجيك_بويلتينس_وبتيونال_بريفيكس` | `json_logic.cert_logic.builtins.OPTIONAL_PREFIX` | ثابت |

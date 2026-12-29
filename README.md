Last updated: 2026-12-05

# مكتبة flyteidl2 للغة APL

مكتبة buf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `buf`.

## التثبيت

```
عمار مكتبة تحميل flyteidl2
```

أو من داخل مشروعك:

```apl
استورد buf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `buf`، فلازم تكون متسطبة:

```
pip install flyteidl2
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 31، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوف_فاليدات_فاليدات_ب_2_S_ثابت_32_روليس` | `buf.validate.validate_pb2.SFixed32Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_S_ثابت_64_روليس` | `buf.validate.validate_pb2.SFixed64Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_S_صحيح_32_روليس` | `buf.validate.validate_pb2.SInt32Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_S_صحيح_64_روليس` | `buf.validate.validate_pb2.SInt64Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_U_صحيح_32_روليس` | `buf.validate.validate_pb2.UInt32Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_U_صحيح_64_روليس` | `buf.validate.validate_pb2.UInt64Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_أي_روليس` | `buf.validate.validate_pb2.AnyRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_بايتات_روليس` | `buf.validate.validate_pb2.BytesRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_بريديفينيد_روليس` | `buf.validate.validate_pb2.PredefinedRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_تيميستامب_روليس` | `buf.validate.validate_pb2.TimestampRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_ثابت_32_روليس` | `buf.validate.validate_pb2.Fixed32Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_ثابت_64_روليس` | `buf.validate.validate_pb2.Fixed64Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_داوبل_روليس` | `buf.validate.validate_pb2.DoubleRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_دوراتيون_روليس` | `buf.validate.validate_pb2.DurationRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_رول` | `buf.validate.validate_pb2.Rule` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_ريبيتيد_روليس` | `buf.validate.validate_pb2.RepeatedRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_صحيح_32_روليس` | `buf.validate.validate_pb2.Int32Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_صحيح_64_روليس` | `buf.validate.validate_pb2.Int64Rules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_طبّق_روليس` | `buf.validate.validate_pb2.MapRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_عشري_روليس` | `buf.validate.validate_pb2.FloatRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_فيلد_روليس` | `buf.validate.validate_pb2.FieldRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_فيلد_مسار` | `buf.validate.validate_pb2.FieldPath` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_فيلد_مسار_يليمينت` | `buf.validate.validate_pb2.FieldPathElement` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_فيولاتيون` | `buf.validate.validate_pb2.Violation` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_فيولاتيونس` | `buf.validate.validate_pb2.Violations` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_منطقي_روليس` | `buf.validate.validate_pb2.BoolRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_ميساج_روليس` | `buf.validate.validate_pb2.MessageRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_ميساج_ونيوف_رول` | `buf.validate.validate_pb2.MessageOneofRule` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_نص_روليس` | `buf.validate.validate_pb2.StringRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_ونيوف_روليس` | `buf.validate.validate_pb2.OneofRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_ينوم_روليس` | `buf.validate.validate_pb2.EnumRules` | دالة |
| `بوف_فاليدات_فاليدات_ب_2_FIELD_FIELD_رقم` | `buf.validate.validate_pb2.FIELD_FIELD_NUMBER` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_KNOWN_REGEX_HTTP_هيدير_NAME` | `buf.validate.validate_pb2.KNOWN_REGEX_HTTP_HEADER_NAME` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_KNOWN_REGEX_HTTP_هيدير_VALUE` | `buf.validate.validate_pb2.KNOWN_REGEX_HTTP_HEADER_VALUE` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_KNOWN_REGEX_ونسبيسيفيد` | `buf.validate.validate_pb2.KNOWN_REGEX_UNSPECIFIED` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_ONEOF_FIELD_رقم` | `buf.validate.validate_pb2.ONEOF_FIELD_NUMBER` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_بريديفينيد_FIELD_رقم` | `buf.validate.validate_pb2.PREDEFINED_FIELD_NUMBER` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_ميساج_FIELD_رقم` | `buf.validate.validate_pb2.MESSAGE_FIELD_NUMBER` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_يجنور_IF_ZERO_VALUE` | `buf.validate.validate_pb2.IGNORE_IF_ZERO_VALUE` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_يجنور_دائماً` | `buf.validate.validate_pb2.IGNORE_ALWAYS` | ثابت |
| `بوف_فاليدات_فاليدات_ب_2_يجنور_ونسبيسيفيد` | `buf.validate.validate_pb2.IGNORE_UNSPECIFIED` | ثابت |

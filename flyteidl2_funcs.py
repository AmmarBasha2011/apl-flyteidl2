"""مولّد تلقائياً — مكتبة flyteidl2 لـ APL.

مكتبة buf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية buf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLYTEIDL2_FUNCS = {
    "بوف_فاليدات_فاليدات_ب_2_S_ثابت_32_روليس": "buf.validate.validate_pb2.SFixed32Rules",
    "بوف_فاليدات_فاليدات_ب_2_S_ثابت_64_روليس": "buf.validate.validate_pb2.SFixed64Rules",
    "بوف_فاليدات_فاليدات_ب_2_S_صحيح_32_روليس": "buf.validate.validate_pb2.SInt32Rules",
    "بوف_فاليدات_فاليدات_ب_2_S_صحيح_64_روليس": "buf.validate.validate_pb2.SInt64Rules",
    "بوف_فاليدات_فاليدات_ب_2_U_صحيح_32_روليس": "buf.validate.validate_pb2.UInt32Rules",
    "بوف_فاليدات_فاليدات_ب_2_U_صحيح_64_روليس": "buf.validate.validate_pb2.UInt64Rules",
    "بوف_فاليدات_فاليدات_ب_2_أي_روليس": "buf.validate.validate_pb2.AnyRules",
    "بوف_فاليدات_فاليدات_ب_2_بايتات_روليس": "buf.validate.validate_pb2.BytesRules",
    "بوف_فاليدات_فاليدات_ب_2_بريديفينيد_روليس": "buf.validate.validate_pb2.PredefinedRules",
    "بوف_فاليدات_فاليدات_ب_2_تيميستامب_روليس": "buf.validate.validate_pb2.TimestampRules",
    "بوف_فاليدات_فاليدات_ب_2_ثابت_32_روليس": "buf.validate.validate_pb2.Fixed32Rules",
    "بوف_فاليدات_فاليدات_ب_2_ثابت_64_روليس": "buf.validate.validate_pb2.Fixed64Rules",
    "بوف_فاليدات_فاليدات_ب_2_داوبل_روليس": "buf.validate.validate_pb2.DoubleRules",
    "بوف_فاليدات_فاليدات_ب_2_دوراتيون_روليس": "buf.validate.validate_pb2.DurationRules",
    "بوف_فاليدات_فاليدات_ب_2_رول": "buf.validate.validate_pb2.Rule",
    "بوف_فاليدات_فاليدات_ب_2_ريبيتيد_روليس": "buf.validate.validate_pb2.RepeatedRules",
    "بوف_فاليدات_فاليدات_ب_2_صحيح_32_روليس": "buf.validate.validate_pb2.Int32Rules",
    "بوف_فاليدات_فاليدات_ب_2_صحيح_64_روليس": "buf.validate.validate_pb2.Int64Rules",
    "بوف_فاليدات_فاليدات_ب_2_طبّق_روليس": "buf.validate.validate_pb2.MapRules",
    "بوف_فاليدات_فاليدات_ب_2_عشري_روليس": "buf.validate.validate_pb2.FloatRules",
    "بوف_فاليدات_فاليدات_ب_2_فيلد_روليس": "buf.validate.validate_pb2.FieldRules",
    "بوف_فاليدات_فاليدات_ب_2_فيلد_مسار": "buf.validate.validate_pb2.FieldPath",
    "بوف_فاليدات_فاليدات_ب_2_فيلد_مسار_يليمينت": "buf.validate.validate_pb2.FieldPathElement",
    "بوف_فاليدات_فاليدات_ب_2_فيولاتيون": "buf.validate.validate_pb2.Violation",
    "بوف_فاليدات_فاليدات_ب_2_فيولاتيونس": "buf.validate.validate_pb2.Violations",
    "بوف_فاليدات_فاليدات_ب_2_منطقي_روليس": "buf.validate.validate_pb2.BoolRules",
    "بوف_فاليدات_فاليدات_ب_2_ميساج_روليس": "buf.validate.validate_pb2.MessageRules",
    "بوف_فاليدات_فاليدات_ب_2_ميساج_ونيوف_رول": "buf.validate.validate_pb2.MessageOneofRule",
    "بوف_فاليدات_فاليدات_ب_2_نص_روليس": "buf.validate.validate_pb2.StringRules",
    "بوف_فاليدات_فاليدات_ب_2_ونيوف_روليس": "buf.validate.validate_pb2.OneofRules",
    "بوف_فاليدات_فاليدات_ب_2_ينوم_روليس": "buf.validate.validate_pb2.EnumRules",
}

FLYTEIDL2_CONSTS = {
    "بوف_فاليدات_فاليدات_ب_2_FIELD_FIELD_رقم": "buf.validate.validate_pb2.FIELD_FIELD_NUMBER",
    "بوف_فاليدات_فاليدات_ب_2_KNOWN_REGEX_HTTP_هيدير_NAME": "buf.validate.validate_pb2.KNOWN_REGEX_HTTP_HEADER_NAME",
    "بوف_فاليدات_فاليدات_ب_2_KNOWN_REGEX_HTTP_هيدير_VALUE": "buf.validate.validate_pb2.KNOWN_REGEX_HTTP_HEADER_VALUE",
    "بوف_فاليدات_فاليدات_ب_2_KNOWN_REGEX_ونسبيسيفيد": "buf.validate.validate_pb2.KNOWN_REGEX_UNSPECIFIED",
    "بوف_فاليدات_فاليدات_ب_2_ONEOF_FIELD_رقم": "buf.validate.validate_pb2.ONEOF_FIELD_NUMBER",
    "بوف_فاليدات_فاليدات_ب_2_بريديفينيد_FIELD_رقم": "buf.validate.validate_pb2.PREDEFINED_FIELD_NUMBER",
    "بوف_فاليدات_فاليدات_ب_2_ميساج_FIELD_رقم": "buf.validate.validate_pb2.MESSAGE_FIELD_NUMBER",
    "بوف_فاليدات_فاليدات_ب_2_يجنور_IF_ZERO_VALUE": "buf.validate.validate_pb2.IGNORE_IF_ZERO_VALUE",
    "بوف_فاليدات_فاليدات_ب_2_يجنور_دائماً": "buf.validate.validate_pb2.IGNORE_ALWAYS",
    "بوف_فاليدات_فاليدات_ب_2_يجنور_ونسبيسيفيد": "buf.validate.validate_pb2.IGNORE_UNSPECIFIED",
}

IMPORT_MODULES = ['buf', 'buf.validate.validate_pb2']
IMPORT_CHECK = r"(?<![\w.])(?:buf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLYTEIDL2_HELP = [
    "# flyteidl2 - مكتبة buf للغة APL",
]

_FLYTEIDL2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flyteidl2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLYTEIDL2_CONSTS:
        return FLYTEIDL2_CONSTS[word]
    if word in FLYTEIDL2_FUNCS:
        return FLYTEIDL2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLYTEIDL2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLYTEIDL2_TOKEN.sub(_flyteidl2_replace, text)

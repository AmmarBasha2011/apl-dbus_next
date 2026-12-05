"""مولّد تلقائياً — مكتبة dbus_next لـ APL.

مكتبة dbus_next للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbus_next، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBUS_NEXT_FUNCS = {
    "دبوس_التالي_اوث_اوث_انونيماوس": "dbus_next.auth.AuthAnnonymous",
    "دبوس_التالي_اوث_اوث_يكستيرنال": "dbus_next.auth.AuthExternal",
    "دبوس_التالي_اوث_اوثينتيكاتور": "dbus_next.auth.Authenticator",
    "دبوس_التالي_بروكسي_وبجيكت_أساس_بروكسي_وبجيكت": "dbus_next.proxy_object.BaseProxyObject",
    "دبوس_التالي_بروكسي_وبجيكت_أساس_بروكسي_وبجيكت_جلب_تشيلدرين": "dbus_next.proxy_object.BaseProxyObject.get_children",
    "دبوس_التالي_بروكسي_وبجيكت_أساس_بروكسي_وبجيكت_جلب_ينتيرفاك": "dbus_next.proxy_object.BaseProxyObject.get_interface",
    "دبوس_التالي_بروكسي_وبجيكت_أساس_بروكسي_ينتيرفاك": "dbus_next.proxy_object.BaseProxyInterface",
    "دبوس_التالي_جليب_بروكسي_وبجيكت_بروكسي_وبجيكت": "dbus_next.glib.proxy_object.ProxyObject",
    "دبوس_التالي_جليب_بروكسي_وبجيكت_بروكسي_وبجيكت_جلب_تشيلدرين": "dbus_next.glib.proxy_object.ProxyObject.get_children",
    "دبوس_التالي_جليب_بروكسي_وبجيكت_بروكسي_وبجيكت_جلب_ينتيرفاك": "dbus_next.glib.proxy_object.ProxyObject.get_interface",
    "دبوس_التالي_جليب_بروكسي_وبجيكت_بروكسي_ينتيرفاك": "dbus_next.glib.proxy_object.ProxyInterface",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس": "dbus_next.glib.message_bus.MessageBus",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_استدعاء": "dbus_next.glib.message_bus.MessageBus.call",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_استدعاء_تزامن": "dbus_next.glib.message_bus.MessageBus.call_sync",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_جلب_بروكسي_وبجيكت": "dbus_next.glib.message_bus.MessageBus.get_proxy_object",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_ريكويست_اسم_تزامن": "dbus_next.glib.message_bus.MessageBus.request_name_sync",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_ريليس_اسم_تزامن": "dbus_next.glib.message_bus.MessageBus.release_name_sync",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_سيند": "dbus_next.glib.message_bus.MessageBus.send",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_كونيكت": "dbus_next.glib.message_bus.MessageBus.connect",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_كونيكت_تزامن": "dbus_next.glib.message_bus.MessageBus.connect_sync",
    "دبوس_التالي_جليب_ميساج_بوس_ميساج_بوس_ينتروسبيكت_تزامن": "dbus_next.glib.message_bus.MessageBus.introspect_sync",
    "دبوس_التالي_سيجناتور_سيجناتور_تري": "dbus_next.signature.SignatureTree",
    "دبوس_التالي_سيجناتور_سيجناتور_تري_فيريفي": "dbus_next.signature.SignatureTree.verify",
    "دبوس_التالي_سيجناتور_سيجناتور_نوع": "dbus_next.signature.SignatureType",
    "دبوس_التالي_سيجناتور_سيجناتور_نوع_فيريفي": "dbus_next.signature.SignatureType.verify",
    "دبوس_التالي_سيجناتور_فاريانت": "dbus_next.signature.Variant",
    "دبوس_التالي_سيرفيك_دبوس_بروبيرتي": "dbus_next.service.dbus_property",
    "دبوس_التالي_سيرفيك_سيجنال": "dbus_next.service.signal",
    "دبوس_التالي_سيرفيك_سيرفيك_ينتيرفاك": "dbus_next.service.ServiceInterface",
    "دبوس_التالي_سيرفيك_سيرفيك_ينتيرفاك_يميت_بروبيرتيس_تشانجيد": "dbus_next.service.ServiceInterface.emit_properties_changed",
    "دبوس_التالي_سيرفيك_سيرفيك_ينتيرفاك_ينتروسبيكت": "dbus_next.service.ServiceInterface.introspect",
    "دبوس_التالي_سيرفيك_ميثود": "dbus_next.service.method",
    "دبوس_التالي_فاليداتورس_اسيرت_بوس_اسم_فاليد": "dbus_next.validators.assert_bus_name_valid",
    "دبوس_التالي_فاليداتورس_اسيرت_ميمبير_اسم_فاليد": "dbus_next.validators.assert_member_name_valid",
    "دبوس_التالي_فاليداتورس_اسيرت_وبجيكت_مسار_فاليد": "dbus_next.validators.assert_object_path_valid",
    "دبوس_التالي_فاليداتورس_اسيرت_ينتيرفاك_اسم_فاليد": "dbus_next.validators.assert_interface_name_valid",
    "دبوس_التالي_فاليداتورس_هل_بوس_اسم_فاليد": "dbus_next.validators.is_bus_name_valid",
    "دبوس_التالي_فاليداتورس_هل_ميمبير_اسم_فاليد": "dbus_next.validators.is_member_name_valid",
    "دبوس_التالي_فاليداتورس_هل_وبجيكت_مسار_فاليد": "dbus_next.validators.is_object_path_valid",
    "دبوس_التالي_فاليداتورس_هل_ينتيرفاك_اسم_فاليد": "dbus_next.validators.is_interface_name_valid",
    "دبوس_التالي_كونستانتس_ارج_ديريكتيون": "dbus_next.constants.ArgDirection",
    "دبوس_التالي_كونستانتس_اسم_علم": "dbus_next.constants.NameFlag",
    "دبوس_التالي_كونستانتس_بروبيرتي_اكسيس": "dbus_next.constants.PropertyAccess",
    "دبوس_التالي_كونستانتس_بروبيرتي_اكسيس_ريدابل": "dbus_next.constants.PropertyAccess.readable",
    "دبوس_التالي_كونستانتس_بروبيرتي_اكسيس_وريتابل": "dbus_next.constants.PropertyAccess.writable",
    "دبوس_التالي_كونستانتس_بوس_نوع": "dbus_next.constants.BusType",
    "دبوس_التالي_كونستانتس_خطأ_نوع": "dbus_next.constants.ErrorType",
    "دبوس_التالي_كونستانتس_ريكويست_اسم_ريبلي": "dbus_next.constants.RequestNameReply",
    "دبوس_التالي_كونستانتس_ريليس_اسم_ريبلي": "dbus_next.constants.ReleaseNameReply",
    "دبوس_التالي_كونستانتس_ميساج_علم": "dbus_next.constants.MessageFlag",
    "دبوس_التالي_كونستانتس_ميساج_نوع": "dbus_next.constants.MessageType",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس": "dbus_next.message_bus.BaseMessageBus",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_أضف_ميساج_هاندلير": "dbus_next.message_bus.BaseMessageBus.add_message_handler",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_احذف_ميساج_هاندلير": "dbus_next.message_bus.BaseMessageBus.remove_message_handler",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_التالي_سيريال": "dbus_next.message_bus.BaseMessageBus.next_serial",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_جلب_بروكسي_وبجيكت": "dbus_next.message_bus.BaseMessageBus.get_proxy_object",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_ديسكونيكت": "dbus_next.message_bus.BaseMessageBus.disconnect",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_ريكويست_اسم": "dbus_next.message_bus.BaseMessageBus.request_name",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_ريليس_اسم": "dbus_next.message_bus.BaseMessageBus.release_name",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_سيند": "dbus_next.message_bus.BaseMessageBus.send",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_ونيكسبورت": "dbus_next.message_bus.BaseMessageBus.unexport",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_يكسبورت": "dbus_next.message_bus.BaseMessageBus.export",
    "دبوس_التالي_ميساج_بوس_أساس_ميساج_بوس_ينتروسبيكت": "dbus_next.message_bus.BaseMessageBus.introspect",
    "دبوس_التالي_ميساج_ميساج": "dbus_next.message.Message",
    "دبوس_التالي_ميساج_ميساج_جديد_خطأ": "dbus_next.message.Message.new_error",
    "دبوس_التالي_ميساج_ميساج_جديد_سيجنال": "dbus_next.message.Message.new_signal",
    "دبوس_التالي_ميساج_ميساج_جديد_ميثود_ريتورن": "dbus_next.message.Message.new_method_return",
    "دبوس_التالي_يرورس_D_بوس_خطأ": "dbus_next.errors.DBusError",
    "دبوس_التالي_يرورس_اوث_خطأ": "dbus_next.errors.AuthError",
    "دبوس_التالي_يرورس_سيجناتور_بودي_ميسماتش_خطأ": "dbus_next.errors.SignatureBodyMismatchError",
    "دبوس_التالي_يرورس_سيجنال_ديسابليد_خطأ": "dbus_next.errors.SignalDisabledError",
    "دبوس_التالي_يرورس_ينتيرفاك_نوت_فاوند_خطأ": "dbus_next.errors.InterfaceNotFoundError",
    "دبوس_التالي_يرورس_ينفاليد_ادريس_خطأ": "dbus_next.errors.InvalidAddressError",
    "دبوس_التالي_يرورس_ينفاليد_بوس_اسم_خطأ": "dbus_next.errors.InvalidBusNameError",
    "دبوس_التالي_يرورس_ينفاليد_سيجناتور_خطأ": "dbus_next.errors.InvalidSignatureError",
    "دبوس_التالي_يرورس_ينفاليد_ميساج_خطأ": "dbus_next.errors.InvalidMessageError",
    "دبوس_التالي_يرورس_ينفاليد_ميمبير_اسم_خطأ": "dbus_next.errors.InvalidMemberNameError",
    "دبوس_التالي_يرورس_ينفاليد_وبجيكت_مسار_خطأ": "dbus_next.errors.InvalidObjectPathError",
    "دبوس_التالي_يرورس_ينفاليد_ينتروسبيكتيون_خطأ": "dbus_next.errors.InvalidIntrospectionError",
    "دبوس_التالي_يرورس_ينفاليد_ينتيرفاك_اسم_خطأ": "dbus_next.errors.InvalidInterfaceNameError",
    "دبوس_التالي_ينتروسبيكتيون_ارج": "dbus_next.introspection.Arg",
    "دبوس_التالي_ينتروسبيكتيون_ارج_إلى_كسمل": "dbus_next.introspection.Arg.to_xml",
    "دبوس_التالي_ينتروسبيكتيون_ارج_فروم_كسمل": "dbus_next.introspection.Arg.from_xml",
    "دبوس_التالي_ينتروسبيكتيون_بروبيرتي": "dbus_next.introspection.Property",
    "دبوس_التالي_ينتروسبيكتيون_بروبيرتي_إلى_كسمل": "dbus_next.introspection.Property.to_xml",
    "دبوس_التالي_ينتروسبيكتيون_بروبيرتي_فروم_كسمل": "dbus_next.introspection.Property.from_xml",
    "دبوس_التالي_ينتروسبيكتيون_سيجنال": "dbus_next.introspection.Signal",
    "دبوس_التالي_ينتروسبيكتيون_سيجنال_إلى_كسمل": "dbus_next.introspection.Signal.to_xml",
    "دبوس_التالي_ينتروسبيكتيون_سيجنال_فروم_كسمل": "dbus_next.introspection.Signal.from_xml",
    "دبوس_التالي_ينتروسبيكتيون_ميثود": "dbus_next.introspection.Method",
    "دبوس_التالي_ينتروسبيكتيون_ميثود_إلى_كسمل": "dbus_next.introspection.Method.to_xml",
    "دبوس_التالي_ينتروسبيكتيون_ميثود_فروم_كسمل": "dbus_next.introspection.Method.from_xml",
    "دبوس_التالي_ينتروسبيكتيون_نود": "dbus_next.introspection.Node",
    "دبوس_التالي_ينتروسبيكتيون_نود_إلى_كسمل": "dbus_next.introspection.Node.to_xml",
    "دبوس_التالي_ينتروسبيكتيون_نود_افتراضي": "dbus_next.introspection.Node.default",
    "دبوس_التالي_ينتروسبيكتيون_نود_بارس": "dbus_next.introspection.Node.parse",
    "دبوس_التالي_ينتروسبيكتيون_نود_توسترينج": "dbus_next.introspection.Node.tostring",
    "دبوس_التالي_ينتروسبيكتيون_نود_فروم_كسمل": "dbus_next.introspection.Node.from_xml",
    "دبوس_التالي_ينتروسبيكتيون_ينتيرفاك": "dbus_next.introspection.Interface",
    "دبوس_التالي_ينتروسبيكتيون_ينتيرفاك_إلى_كسمل": "dbus_next.introspection.Interface.to_xml",
    "دبوس_التالي_ينتروسبيكتيون_ينتيرفاك_فروم_كسمل": "dbus_next.introspection.Interface.from_xml",
    "دبوس_التالي_يو_بروكسي_وبجيكت_بروكسي_وبجيكت": "dbus_next.aio.proxy_object.ProxyObject",
    "دبوس_التالي_يو_بروكسي_وبجيكت_بروكسي_وبجيكت_جلب_تشيلدرين": "dbus_next.aio.proxy_object.ProxyObject.get_children",
    "دبوس_التالي_يو_بروكسي_وبجيكت_بروكسي_وبجيكت_جلب_ينتيرفاك": "dbus_next.aio.proxy_object.ProxyObject.get_interface",
    "دبوس_التالي_يو_بروكسي_وبجيكت_بروكسي_ينتيرفاك": "dbus_next.aio.proxy_object.ProxyInterface",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس": "dbus_next.aio.message_bus.MessageBus",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_استدعاء": "dbus_next.aio.message_bus.MessageBus.call",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_انتظار_فور_ديسكونيكت": "dbus_next.aio.message_bus.MessageBus.wait_for_disconnect",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_جلب_بروكسي_وبجيكت": "dbus_next.aio.message_bus.MessageBus.get_proxy_object",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_ريكويست_اسم": "dbus_next.aio.message_bus.MessageBus.request_name",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_ريليس_اسم": "dbus_next.aio.message_bus.MessageBus.release_name",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_سيند": "dbus_next.aio.message_bus.MessageBus.send",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_كونيكت": "dbus_next.aio.message_bus.MessageBus.connect",
    "دبوس_التالي_يو_ميساج_بوس_ميساج_بوس_ينتروسبيكت": "dbus_next.aio.message_bus.MessageBus.introspect",
}

DBUS_NEXT_CONSTS = {
    "دبوس_التالي_كونستانتس_اسم_علم_ALLOW_ريبلاسيمينت": "dbus_next.constants.NameFlag.ALLOW_REPLACEMENT",
    "دبوس_التالي_كونستانتس_اسم_علم_DO_NOT_QUEUE": "dbus_next.constants.NameFlag.DO_NOT_QUEUE",
    "دبوس_التالي_كونستانتس_اسم_علم_NONE": "dbus_next.constants.NameFlag.NONE",
    "دبوس_التالي_كونستانتس_اسم_علم_ريبلاك_يكسيستينج": "dbus_next.constants.NameFlag.REPLACE_EXISTING",
    "دبوس_التالي_كونستانتس_ميساج_علم_ALLOW_ينتيراكتيف_اوثوريزاتيون": "dbus_next.constants.MessageFlag.ALLOW_INTERACTIVE_AUTHORIZATION",
    "دبوس_التالي_كونستانتس_ميساج_علم_NONE": "dbus_next.constants.MessageFlag.NONE",
    "دبوس_التالي_كونستانتس_ميساج_علم_NO_REPLY_يكسبيكتيد": "dbus_next.constants.MessageFlag.NO_REPLY_EXPECTED",
    "دبوس_التالي_كونستانتس_ميساج_علم_NO_اوتوستارت": "dbus_next.constants.MessageFlag.NO_AUTOSTART",
    "دبوس_التالي_ميساج_بروتوكول_فيرسيون": "dbus_next.message.PROTOCOL_VERSION",
    "دبوس_التالي_ميساج_ليتل_ينديان": "dbus_next.message.LITTLE_ENDIAN",
}

IMPORT_MODULES = ['dbus_next', 'dbus_next.aio.message_bus', 'dbus_next.aio.proxy_object', 'dbus_next.auth', 'dbus_next.constants', 'dbus_next.errors', 'dbus_next.glib.message_bus', 'dbus_next.glib.proxy_object', 'dbus_next.introspection', 'dbus_next.message', 'dbus_next.message_bus', 'dbus_next.proxy_object', 'dbus_next.service', 'dbus_next.signature', 'dbus_next.validators']
IMPORT_CHECK = r"(?<![\w.])(?:dbus_next)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBUS_NEXT_HELP = [
    "# dbus_next - مكتبة dbus_next للغة APL",
]

_DBUS_NEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbus_next_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBUS_NEXT_CONSTS:
        return DBUS_NEXT_CONSTS[word]
    if word in DBUS_NEXT_FUNCS:
        return DBUS_NEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBUS_NEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBUS_NEXT_TOKEN.sub(_dbus_next_replace, text)

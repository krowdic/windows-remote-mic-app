"""Traditional Chinese translation for application labels (not user content)."""
import ctypes
import sys
from ctypes import wintypes
from functools import lru_cache

@lru_cache(maxsize=2048)
def to_traditional(text):
    if not text:
        return text
    if sys.platform == "win32":
        try:
            api = ctypes.WinDLL("kernel32", use_last_error=True).LCMapStringEx
            api.argtypes = (wintypes.LPCWSTR, wintypes.DWORD, wintypes.LPCWSTR,
                            ctypes.c_int, wintypes.LPWSTR, ctypes.c_int,
                            ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p)
            api.restype = ctypes.c_int
            size = api("zh-TW", 0x04000000, text, -1, None, 0, None, None, None)
            if size > 0:
                buf = ctypes.create_unicode_buffer(size)
                if api("zh-TW", 0x04000000, text, -1, buf, size, None, None, None):
                    text = buf.value
        except (OSError, AttributeError, ValueError, TypeError):
            pass
    for old, new in (("鼠标", "滑鼠"), ("鼠標", "滑鼠"), ("软件", "軟體"),
                     ("軟件", "軟體"), ("程序", "程式"), ("界面", "介面"),
                     ("粘贴", "貼上"), ("粘貼", "貼上"), ("默認", "預設"),
                     ("默认", "預設")):
        text = text.replace(old, new)
    return text

def install_traditional_chinese(app):
    from PySide6.QtCore import QLocale, QTranslator

    class Translator(QTranslator):
        def isEmpty(self):
            return False

        def translate(self, context, sourceText, disambiguation=None, n=-1):
            converted = to_traditional(sourceText)
            return converted if converted != sourceText else None

    QLocale.setDefault(QLocale("zh_TW"))
    translator = Translator(app)
    app.installTranslator(translator)
    return translator

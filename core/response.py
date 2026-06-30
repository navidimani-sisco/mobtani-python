from pathlib import Path
import importlib.util

import settings
import mimetypes
# -------------------------------------
#   تابع کمکی برای لود محتویات فایل
# -------------------------------------
def render_template(filename, context=None):
    TEMPLATE_PATH = settings.TEMPLATE_DIR / filename
    # print(TEMPLATE_PATH)
    if not TEMPLATE_PATH.exists():
        return None

    html = TEMPLATE_PATH.read_text(encoding="utf-8")

    if context:
        for key, value in context.items():        
            html = html.replace( f"{{{{ {key} }}}}" , str(value) )

    return html
# end function render_template
def serve_html(html, headers = None):
    if html:
        return _200(html, headers)
    return _500()
def serve_static_file(path):
    # make system path for file
    FILE_PATH = settings.BASE_DIR / path.lstrip('/')
    print("PATH =", path)
    print("BASE =", settings.BASE_DIR)
    print("FILE =", FILE_PATH)
    if not FILE_PATH.exists():
        return _404()
    # else ....

    # make MIME Type
    content_type, _ = mimetypes.guess_type(FILE_PATH)

    if content_type is None:
        content_type = "application/octet-stream"

    body = FILE_PATH.read_bytes()
    return (
        body,
        200,
        {
            "Content-Type": content_type
        }
    )


def _404():
    return ("صفحه/منبع مورد نظر پیدا نشد. آدرس صفحه را مجددا بررسی کنید.", 404,
        {"Content-Type": "text/plain; charset=utf-8"})
def _500():
    return ("Template not found", 500, {"Content-Type": "text/plain"})
def _200(html, headers = None):
    response_headers = {
        "Content-Type": "text/html; charset=utf-8"
    }
    if headers:
        response_headers.update( headers )
    return (html, 200, response_headers)
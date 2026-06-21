# project2/router.py
import json
from pathlib import Path
import importlib.util

import db_setup
import controllers.message_add, controllers.product_edit, controllers.product_delete, controllers.product_add, controllers.product_show_one, controllers.product_show_all, controllers.message_show_all

import settings
import mimetypes
# -------------------------------------
#   تابع کمکی برای لود محتویات فایل
# -------------------------------------
def render_template(filename, context=None):
    TEMPLATE_PATH = settings.TEMPLATE_DIR / filename

    if not TEMPLATE_PATH.exists():
        return None

    html = TEMPLATE_PATH.read_text(encoding="utf-8")

    if context:
        for key, value in context.items():        
            html = html.replace( f"{{{{ {key} }}}}" , str(value) )

    return html
# end function render_template
def serve_html(html):
    if html:
        return _200(html)
    return _500()
def serve_static_file(path):
    # make system path for file
    FILE_PATH = settings.BASE_DIR / path.lstrip('/')

    if not FILE_PATH.exists():
        return _404()
    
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
def _200(html):
    return (html, 200, {"Content-Type": "text/html; charset=utf-8"})


# -------------------------------------
#   تابع اصلی مسیریابی
# -------------------------------------
def route(path, method, data):
    # get id from path
    path_parts = path.strip("/").split("/")
    id = None
    if path_parts and path_parts[-1].isdigit():
        id = int( path_parts.pop() ) # id = 3
        path = "/" + "/".join( path_parts ) # path = "/admin/product"
    
    # substitute stuffed method 
    if method == "POST" and '_method' in data and data['_method']:
        # if data['_method'][0] in ['PUT', 'PATCH', 'DELETE']:
        method = data['_method'][0].upper()

    # --------------------------
    #  صفحه اصلی (index.html)
    # --------------------------
    match (path, method):
        case ("/setup", "GET"):        
            db_setup.setup_database()
            message = "Database setup completed"
            return (f"<p>{message}</p>", 200, {"Content-Type": "text/html; charset=utf-8"})
        case ("/admin/product/all", "GET") if not id:
            # admin - show product table
            products = controllers.product_show_all.handle()
            rows = ''
            for product in products:
                rows += render_template( "product-table-row.html", product )
            html = render_template( "product-table.html", {'product-rows': rows} )
            return serve_html(html)
        case ("/admin/product", "POST"):
            # admin - add product
            controllers.product_add.handle( data )
            html = 'product added successfully'
            return _200(html)
        case ("/admin/user", "POST"):
            # admin - add product
            controllers.user_add.handle( data )
            html = 'user added successfully'
            return _200(html)
        
        case ("/admin/product", "GET") if not id:
            html = render_template("product-form.html")
            return serve_html(html)
        case ("/admin/product", "GET") if id: # id included in path
            # admin - edit product - show one product in a form
            product = controllers.product_show_one.handle( id ) # CONTROLLER fetches product 3 data 
            html = render_template("product-form-edit.html", product)
            
        case ("/admin/product", "PUT") if id:
            # admin - edit product - submit of a form
            product = controllers.product_edit.handle( data, id ) # CONTROLLER fetches product 3 data 
            html = 'product edited successfully'
            return serve_html(html)
        case ("/admin/product", "DELETE") if id:
            # admin - DELETE product - submit of a form
            product = controllers.product_delete.handle( id ) # Controller DELETES product 3 
            html = 'product DELETED successfully'
            return serve_html(html)
        case ("/product/all", "GET"):
            # show product list
            products = controllers.product_show_all.handle()
            cards = ''
            for product in products:
                cards += render_template( "product-card.html", product )
            html = render_template( "catalog.html", {'cards': cards} )
            return serve_html(html)
            
        case ("/basket", "POST") if id:
            # admin - add product
            controllers.basket_add.handle( id )
            html = 'product added to basket successfully'
            return _200(html)
            

        # case "/":
        #     html = render_template("index.html")
        #     if html:
        #         return (html, 200, {"Content-Type": "text/html; charset=utf-8"})
        #     return ("Template index.html not found", 500, {"Content-Type": "text/plain"})

        # # --------------------------
        # #  مسیر contact
        # # --------------------------
        # case "/contact/all":
            
        #     data = controllers.message_show_all.handle( )
        #     print(data)
        #     return  ('<p>all messages</p>', 200, {"Content-Type": "text/html; charset=utf-8"})
        # case "/contact":
        #     if method == "GET":
        #         html = render_template("contact.html")
        #         if html:
        #             return (html, 200, {"Content-Type": "text/html; charset=utf-8"})
        #         return ("Template contact.html not found", 500, {"Content-Type": "text/plain"})
        #     elif method == "POST":
        #         # فراخوانی controller برای درج اطلاعات در دیتابیس
        #         controllers.message_add.handle( body )
        #         return  ('message added successfully', 200, {"Content-Type": "text/html; charset=utf-8"})
                

        # # --------------------------
        # #  مسیر about
        # # --------------------------
        # case "/about":
        #     html = render_template("about.html")
        #     if html:
        #         return (html, 200, {"Content-Type": "text/html; charset=utf-8"})
        #     return ("Template about.html not found", 500, {"Content-Type": "text/plain"})

        # # --------------------------
        # #  مثال JSON
        # # --------------------------
        # case "/api/status":
        #     data = {"project": "project2", "status": "ok"}
        #     return (json.dumps(data, ensure_ascii=False), 200,
        #             {"Content-Type": "application/json"})

        # # --------------------------
        # #  مثال POST echo
        # # --------------------------
        # case "/api/echo" if method == "POST":
        #     data = {"received": body, "length": len(body)}
        #     return (json.dumps(data, ensure_ascii=False), 200,
        #             {"Content-Type": "application/json"})

        # --------------------------
        # مسیر نامعتبر
        # --------------------------
        case _ if path.startswith("/static/"):
            return serve_static_file(path)
        case _:
            return _404()
# end function route
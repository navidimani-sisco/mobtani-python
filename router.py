# project2/router.py
import json
from pathlib import Path
import importlib.util

import db_setup
# import controllers
import controllers.user_add, controllers.user_login
import controllers.message_add, controllers.product_edit, controllers.product_delete, controllers.product_add, controllers.product_show_one, controllers.product_show_all, controllers.message_show_all

# import core functions
from core import auth, response, response_headers


import settings

# -------------------------------------
#   تابع اصلی مسیریابی
# -------------------------------------
def route(path, method, data, request_headers):
    # authorize admin path
    print(request_headers)
    if path.startswith("/admin"):
        # check if session_id exists in header # 401
        session_id = response_headers.get_cookie( request_headers, "session_id" )
        if not session_id:
            return response._401() #unauthorized

        # check if user is not logged in # session is valid (exist in database)
        user_id = auth.get_current_user( session_id ) # 401
        if not user_id:
            return response._401() #unauthorized
        # check if user is not admin # user role is admin based on database (users table)
        if not auth.is_admin( user_id ):
            response._403()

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

    match (path, method):
        case ("/setup", "GET"):        
            db_setup.setup_database()
            html = "<p>Database setup completed</p>"
            return response._200(html)
        case ("/admin/product/all", "GET") if not id:
            # admin - show product table
            products = controllers.product_show_all.handle()
            rows = ''
            for product in products:
                rows += response.render_template( "product-table-row.html", product )
            html = response.render_master( "product-table.html", {'product-rows': rows} )
            return response.serve_html(html)
        case ("/admin/product", "POST"):
            # admin - add product
            controllers.product_add.handle( data )
            html = 'product added successfully'
            return response._200(html)
        case ("/admin/user", "POST"):
            # admin - add product
            controllers.user_add.handle( data )
            html = 'user added successfully'
            return response._200(html)
        
        case ("/admin/product", "GET") if not id:
            html = response.render_master("product-form.html", title='افزودن محصول', master='master-admin.html')
            return response.serve_html(html)
        case ("/admin/product", "GET") if id: # id included in path
            # admin - edit product - show one product in a form
            product = controllers.product_show_one.handle( id ) # CONTROLLER fetches product 3 data 
            html = response.render_template("product-form-edit.html", product)
            return response.serve_html(html)
            
        case ("/admin/product", "PUT") if id:
            # admin - edit product - submit of a form
            product = controllers.product_edit.handle( data, id ) # CONTROLLER fetches product 3 data 
            html = 'product edited successfully'
            return response.serve_html(html)
        case ("/admin/product", "DELETE") if id:
            # admin - DELETE product - submit of a form
            product = controllers.product_delete.handle( id ) # Controller DELETES product 3 
            html = 'product DELETED successfully'
            return response.serve_html(html)
        case ("/product/all", "GET"):
            # show product list
            # 1. get products from database
            products = controllers.product_show_all.handle()

            # 2. make cards from products
            cards = ''
            for product in products:
                cards += response.render_template( "product-card.html", product )

            # 3. render catalog page with pre-made cards
            html = response.render_master( "catalog.html", {'cards': cards}, 'کاتالوگ محصولات' )
            return response.serve_html(html)
            
        case ("/basket", "POST") if id:
            # admin - add product
            controllers.basket_add.handle( id )
            html = 'product added to basket successfully'
            return response._200(html)

        case ("/login", "GET"):
            context = {'error': ''}
            html = response.render_template("login-form.html", context)
            return response.serve_html(html)
        case ("/login", "POST"):
            # user login - submit of form
            user = controllers.user_login.handle( data )
            if user:
                # 1. create session
                session_id = auth.create_session(user['id'])
                # 2. set session cookie
                headers = response_headers.set_cookie( 'session_id', session_id )
                html = "you logged in successfully"
                # return response.serve_html( html, headers )
                return response_headers.redirect('dashboard', headers)
            else:
                context = {'error': 'username or password is incorrect'} # 401
                html = response.render_template("login-form.html", context)
                return response.serve_html(html)

        # case "/":
        #     html = response.render_template("index.html")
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
        #         html = response.render_template("contact.html")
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
        #     html = response.render_template("about.html")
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
        # مسیر ویژه فایل‌های استاتیک
        # --------------------------
        case _ if path.startswith("/static/"):
            return response.serve_static_file(path)
        # --------------------------
        # مسیر نامعتبر
        # --------------------------
        case _:
            return response._404()
# end function route
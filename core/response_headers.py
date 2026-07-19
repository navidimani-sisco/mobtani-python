def make_set_cookie_header(name, value, path="/"):
    return f"{name}={value}; Path={path}; HttpOnly"

def set_cookie(name, value, headers = {}):    
    headers["Set-Cookie"] = make_set_cookie_header(name, value)
    return headers

def make_delete_cookie_header(name, value, path="/"):
    return f"{name}=; Path={path}; Expires=Thu, 01 Jan 1970 00:00:00 GMT; HttpOnly"
def delete_cookie(name, headers = {}):    
    headers["Set-Cookie"] = make_delete_cookie_header(name)
    return headers

def get_cookie(headers, name):
    # get cookie header
    cookie_header = headers.get("Cookie") # headers["cookie"][0]

    if not cookie_header:
        return None

    for item in cookie_header.split(";"):
        key, value = item.strip().split("=", 1)
        if key == name:
            return value

    return None

def redirect(location, headers=None):
    if headers is None:
        headers = {}
    

    headers["Location"] = location

    return (
        "",
        302,
        headers
    )
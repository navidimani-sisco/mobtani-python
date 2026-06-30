def make_set_cookie_header(name, value, path="/"):
    return f"{name}={value}; Path={path}; HttpOnly"

def set_cookie(name, value, headers = {}):    
    headers["Set-Cookie"] = make_set_cookie_header(name, value)
    return headers
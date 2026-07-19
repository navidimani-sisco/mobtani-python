import uuid
import controllers.session_add
def create_session( user_id ):
    # create session id
    session_id = str(uuid.uuid4())
    # add session id to database
    controllers.session_add.handle(session_id, user_id)
    return session_id

def delete_session( session_id ):
    # delete on database
    pass



def get_current_user(session_id):
    # session_id = headers .......
    user_id = controllers.user_get_by_session_id( session_id )
    return user_id

def is_logged_in( session_id ):
    # SELECT * FROM sessions
    # WHERE session_id = ?
    # return true/false
    pass

def is_admin( user_id ):
    # SELECT * FROM users
    # WHERE id = ?
    # return true/false
    pass
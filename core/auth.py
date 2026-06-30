import uuid
import controllers.session_add
def create_session(user_id):
    # create session id
    session_id = str(uuid.uuid4())
    # add session id to database
    controllers.session_add.handle(session_id, user_id)
    return session_id


def get_current_user(headers):
    # session_id = headers .......
    controllers.user_get_by_session_id(session_id)
    pass
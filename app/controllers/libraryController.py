from app.extensions import db
from app.models import Library,User

def create_library(data):
    name = (data.get("name") or "").strip()
    user_id = data.get("user_id")

    if not name:
        return None, "name is required"

    if not user_id:
        return None, "user_id is required"

    user = User.query.get(user_id)
    if not user:
        return None, "user not found"

    library = Library(name=name, user_id=user_id)  
    db.session.add(library)
    db.session.commit()

    return library, None



def update_library(library_id, data):
    library = Library.query.get(library_id)
    if not library:
        return None, "library not found"

    name = data.get("name")
    if name is not None:
        name = name.strip()
        if not name:
            return None, "name cannot be empty"
        library.name = name

    db.session.commit()
    return library, None




def delete_library(library_id):
    library = Library.query.get(library_id)
    if not library:
        return False, "library not found"

    db.session.delete(library)
    db.session.commit()
    return True, None


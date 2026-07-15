from fastapi.params import Depends
from sqlalchemy.orm import Session
from app.integrations.postgres.client import get_db
from app.models import Resource


def create_resource_entry(
    resource_id: str, space_id: str, user_id: str, filename: str, original_filename: str, file_path: str, mime_type: str, size: int, db: Session
):
    
    resource= Resource(
        id=resource_id,
        space_id=space_id,
        user_id=user_id,
        original_filename=original_filename,
        stored_filename=filename,
        storage_path=file_path,
        mime_type=mime_type,
        size=size,
        
    )
    
    db.add(resource)
    db.commit()
    return resource

def get_resource_by_id(resource_id: str, db: Session = Depends(get_db)):
    resource =  db.query(Resource).filter(Resource.id == resource_id).first()
    return resource

def delete_resource(resource_id: str, db: Session = Depends(get_db)):     
        
    resource = db.query(Resource).filter(Resource.id == resource_id).first()
    if resource:
        db.delete(resource)
        db.commit()
        return True
    return False

   
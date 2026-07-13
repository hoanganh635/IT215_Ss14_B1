from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.product import ProductCreate,ProductResponse
from app.services import product as service
router=APIRouter(prefix='/products',tags=['Products'])
@router.get('/',response_model=list[ProductResponse])
def all(db:Session=Depends(get_db)): return service.get_all(db)
@router.get('/{product_id}',response_model=ProductResponse)
def one(product_id:int,db:Session=Depends(get_db)): return service.get_one(db,product_id)
@router.post('/',response_model=ProductResponse)
def create(data:ProductCreate,db:Session=Depends(get_db)): return service.create(db,data)
@router.put('/{product_id}',response_model=ProductResponse)
def update(product_id:int,data:ProductCreate,db:Session=Depends(get_db)): return service.update(db,product_id,data)
@router.delete('/{product_id}')
def delete(product_id:int,db:Session=Depends(get_db)): return service.delete(db,product_id)

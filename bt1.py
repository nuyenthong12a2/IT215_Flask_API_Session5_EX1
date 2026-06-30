from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Sửa lỗi trùng mã sản phẩm")

# ---- DATA GỐC ----
products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]


class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    

    is_code_existed = any(p["code"].upper() == product.code.upper() for p in products)
    
    if is_code_existed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Mã sản phẩm '{product.code}' đã tồn tại trong hệ thống"
        )
    

    new_product = {
        "id": products[-1]["id"] + 1 if products else 1, 
        "code": product.code.upper(), 
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    
    products.append(new_product)

    return {
        "message": "Create product successfully",
        "data": new_product
    }
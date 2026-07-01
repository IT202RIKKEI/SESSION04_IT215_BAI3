from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any


app = FastAPI()


class ProductSchema(BaseModel):

    id: int = Field(..., gt=0, lt=10000, description="Nhập vào id hợp lệ")
    name: str = Field(..., min_length=1, description="Nhập tên hợp lệ")
    price: float = Field(..., gt=0, lt=100000000000000,
                         description="Nhập giá tiền hợp lệ")


products: list[Dict[str, Any]] = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]


@app.get("/products")
def filter_products(keyword: str | None = None,
                    max_price: float | None = None):

    # validate
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=404,
            detail="max_price không được âm"
        )

    result = list(products)

    if keyword:
        result = [p for p in result if keyword.lower(
        ).strip() in p.get("name", "Chưa Xác Định").lower()]

    if max_price:
        result = [p for p in result if p.get("price", 0) < max_price]

    return {
        "message": "Dữ liệu sau khi đã lọc",
        "data": result
    }

# input của bài toán là keyword hoặc max_price
# output là dữ liệu sau khi lọc hoặc mã lỗi
# dùng 1 biến result gán lại giá trị của list hiện tại, duyệt qua keyword và price để lọc ra các điều kiện thõa mãn

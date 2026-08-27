from pydantic import BaseModel, ConfigDict, EmailStr,Field

class SignUp(BaseModel):
    full_name: str
    username: str
    email: EmailStr
    password: str
    confirm_password: str


class Login(BaseModel):
    email: EmailStr
    password:str

class ForgetPassword(BaseModel):
    email:EmailStr
 
class ResetPassword(BaseModel):
    token: str
    new_password:str
    confirm_password:str


class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int
    description: str


class ProductResponse(ProductCreate):
    id: int



class CartItem(BaseModel):
    id:int
    qty:int = Field(gt=0)


class Cart(BaseModel):
    name:str
    id:int
    price:float
    qty:int


    

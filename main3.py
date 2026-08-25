from fastapi import FastAPI,HTTPException,Depends
from jose import jwt,JWTError
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext

app = FastAPI()

#JWT config
SECRET_KEY = "mysecret"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES =30

#PASSWORD HASHING
pwd_context = CryptContext(schemes=["bcrypt"])

#OauthSetup
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

#Dummy userDB
fake_user_db={
    "admin":{
        "username":"admin",
        #"hashed_password":pwd_context.hash("1234")
        "hashed_password":"$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lm" #since line num 15 is showing error
    }
}

#HAsh password
def hash_password(password:str):
    return pwd_context.hash(password)

#verify Password
def varify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

#Create Token
def create_token(data:dict):
    to_encode =data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })
    token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token

#Login API(OAuth2 Form)
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm=Depends()):
    user = fake_user_db.get(form_data.username)
    if not user or not varify_password(form_data.password,user['hashed_password']):
        raise HTTPException(
            status_code=400,
            detail="Invalid username or password"
        )
    access_token = create_token({"sub":form_data.username})

    return {
        "access_token": access_token,
        "token_type":"bearer"
    }

#verifyToken

def verify_token(token:str =Depends(oauth2_schema)):
    try:
        payload= jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid Token"
            )
        return username
    except jwt.JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

#Some Protected Route
@app.get("/protected")
def protected_route(username:str =Depends(verify_token)):
    return {
         "message":"Hello, You are access to this Protected route!",
         "user":username
       
    }



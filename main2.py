from fastapi import FastAPI,HTTPException,Depends,Header
from jose import jwt
from datetime import datetime, timedelta, timezone

app = FastAPI()

SECRET_KEY ="mysecret"

ALGORITHAM = "HS256"    #hs512 // rs256// es256 other algorithamm s

#create token
def create_token(data: dict):
    to_encode= data.copy()
    
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })
    token = jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHAM)
    return token

#Login API (Token Generate)
@app.post("/login")
def login(username:str,password:str):
    if username !='admin' or password != '1234':
        raise HTTPException(
            status_code=401,
            detail="Invalid Username and Password"
        )
    
    token = create_token({
        "sub":username
    })
    return{
        "access_token":token
    }

#Token verify
def verify_token(token:str=Header(None)):
    try:
        
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHAM])
        
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid or Expired Token"
        )
#protected Route
@app.get("/secure")
def secure_data(user =Depends(verify_token)):
    return{
        "message":"Secure Data Accessed",
        "user":user
    }

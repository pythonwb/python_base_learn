from fastapi import FastAPI,Query,Depends


app=FastAPI()



# 定义一个依赖项

async def commons_parameters(skip:int =Query(0,ge=0),
                             limit:int =Query(10,le=50)):
    return {'skip':skip,'limit':limit}





@app.get("/news/new_list")
async def get_news(commons=Depends(commons_parameters)):
    return commons




@app.get("/User/User_list")
async def get_User(commons=Depends(commons_parameters)):
    return commons








from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

class PostModel(BaseModel):
    id: int
    title: str = Field(
            "Title1",
            min_length=3,
            max_length=255,
    )
    text: str
    is_published: bool
    
# class PostPost(PostModel):
#     title: str
#     text: str
    
posts = [
    {
        'id': 0,
        'title': "dsdssd1",
        'text': 'fddffd1',
        'is_published': True
    }
]

templates = Jinja2Templates(directory="app/templates")

# counter = {
#     'value': 0
# }

@app.get('/posts', response_class=HTMLResponse)
def get_published_posts(request: Request):
    published_posts = []
    
    for post in posts:
        if post['is_published'] == True:
            published_posts.append(post)
        
    return templates.TemplateResponse(request, 'posts.html', {
        'request': request,
        'published_posts': published_posts
    })
    
# @app.get('/publish_post',response_class=HTMLResponse)
# async def create_post(request: Request):

#             return templates.TemplateResponse(request, 'publish_post.html', {
#                 'request': request

#             })
    
    

@app.get('/api/posts')
def get_list():
    if posts:
        return posts
    
    else: 
        raise HTTPException(status_code=404, detail="Постов нет")

@app.get('/api/posts/{post_id}')
def get_post_by_id(id: int):
    for post in posts:
        if post['id'] == id:
            return post
        
        else: 
            raise HTTPException(status_code=404, detail="Пост не найден")
        
@app.post('/api/posts', response_model=PostModel, status_code=201)
def create_post(post: PostModel):

    post_data = post.dict()

    
    # counter['value'] += 1
    
    # post_id = counter['value']
    # post_data['id'] = post_id

    for post in posts:
        if post['id'] == post_data['id']:
            raise HTTPException(status_code=409, detail="Пост с таким ID уже есть")
        
        else:  
            posts.append(post_data)
            return "Пост добавлен"

@app.patch('/api/posts/{post_id}')
def update_post(id: int, update: PostModel):
    for post in posts:
        if post['id'] == id:
            
            for i in range (len(posts)):
                if posts[i]['id'] == id:
                    updated_post = update.model_dump()
                    posts[i] = updated_post
                    return "Пост обновлен"
                
        else:
            raise HTTPException(status_code=404, detail="Пост не найден")
        
@app.delete('/api/posts/{post_id}')
def delete_post(id: int):
    for post in posts:
        if post['id'] == id:
            posts.remove(post)
            return "Пост удален"

        else:
            raise HTTPException(status_code=404, detail="Пост не найден")
from fastapi import FastAPI

app = FastAPI()

users = [
    {
        'id': 1, 
        'name': 'Alex'
    },{
        'id': 2, 
        'name': 'Maria'
    },{
        'id': 3, 
        'name': 'Ivan', 
    },{
        'id': 4, 
        'name': 'Elena', 
    }
]

@app.get('/')
def read_users():
    return users

@app.get('/users_count')
def read_users_count():
    return {'count': len(users)}
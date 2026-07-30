# pyrefly: ignore [missing-import]
from fastapi import FastAPI, Query, Body, HTTPException
# pyrefly: ignore [missing-import]
from pydantic import BaseModel

class Post(BaseModel):
    id: int
    title: str
    content: str


app = FastAPI(title="Mini Blog")

BLOG_POST = [
    {
        "id": 1,
        "title": "Hola desde Fastapi",
        "content": "Mi primer post con FastAPI"
    },
    {
        "id": 2,
        "title": "Mi segundo post",
        "content": "Mi segundo post con fastApi"
    },
    {
        "id": 3,
        "title": "Mi tercer post ",
        "content": "FastApi es mas rapido"
    }
]


@app.get("/")
def home():
    return {"message": "Welcome to the Mini Blog"}


@app.get("/posts")
def get_all_posts(query: str | None = Query(default=None, description="Texto para buscar por titulo")):

    if query:
        return [post for post in BLOG_POST if query.lower()
                # list comprehension o comprension de listas
                in post["title"].lower()]
        # results = []
        """for p in BLOG_POST:
            if query.lower() in p["title"].lower():
                results.append(p)
        return {"data": results}"""
    else:
        return {"data": BLOG_POST, "query": query}

# mostrar o no include content


@app.get("/posts/{id}")
def get_post_by_id(id: int, include_content: bool = Query(default=False, description="Incluye o no el contenido del post")):
    for post in BLOG_POST:
        if post['id'] == id:
            if include_content:
                return {"data": post}
            return {"id": post['id'], "title": post['title']}

    return {"error": "Post no encontrado"}


@app.post("/posts")
def create_post(post: Post):
    return {"data": post}
    # if "title" not in post or "content" not in post:
    #     return {"error": "Title y Content son requeridos "}
    # if not str(post["title"]).strip():
    #     return {"error": "El title no puede estar vacio "}
    # new_id = (BLOG_POST[-1]["id"]+1) if BLOG_POST else 1
    # new_post = {"id": new_id,
    #             "title": post["title"], "content": post["content"]}
    # BLOG_POST.append(new_post)
    # return {"message": "Post creado exitosamente", "data": new_post}


@app.put("/posts/{id}")
def updated_post(id: int, data: dict = Body(...)):
    for post in BLOG_POST:
        if post['id'] == id:
            if "title" in data:
                post["title"] = data["title"]
            if "content" in data:
                post["content"] = data["content"]
            return {"message": "Post actualizado exitosamente", "data": post}
    """return {"error": "Post no encontrado"}"""
    raise HTTPException(status_code=404, detail="Post no encontrado")


@app.delete("/posts/{id}", status_code=204)
def delete_post(id: int):
    for index, post in enumerate(BLOG_POST):
        if post["id"] == id:
            BLOG_POST.pop(index)
            return
    raise HTTPException(status_code=404, detail="Post no encontrado")

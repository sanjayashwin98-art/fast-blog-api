from fastapi import FastAPI

app = FastAPI()

# Temporary storage
blogs = []


@app.get("/")
def home():
    return {"message": "Welcome to My Blog API"}


# Create a blog
@app.post("/blogs")
def create_blog(title: str, content: str):

    blog = {
        "id": len(blogs) + 1,
        "title": title,
        "content": content
    }

    blogs.append(blog)

    return {
        "message": "Blog created successfully",
        "blog": blog
    }
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get('/')
def getdata():
    return {"status":200,"Data":"Hello User from UV"}
    

def main():
    uvicorn.run(app, port=5000)


if __name__ == "__main__":
    main()

### Command to write 
# 1. TO build the folder
### uv init <folder-name> (initilizing)
# 2. to load/download dependencies/libraries
### uv add <library-name> (it also add the required libraries)
# 2. run the main.py or any file
### uv run main.py
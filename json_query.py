import json

def read_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def walk(data, path="", depth=0):
    if isinstance(data, dict):
        for key, value in data.items():
            new_path = f"{path}.{key}" if path else key
            
            print(f"{new_path} ({type(value).__name__}) depth={depth}")
            walk(value, new_path, depth+1)
        
    elif isinstance(data, list):
        new_path = f"{path}[]"
        depth += 1
        print(f"{new_path} (list) depth={depth}")
        
        for item in data:
            walk(item, new_path, depth)
    
    else:
        pass     
    
if __name__ == "__main__":
    data = read_json("sample.json")
    walk(data)
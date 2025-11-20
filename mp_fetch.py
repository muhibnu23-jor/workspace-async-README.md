import time
import requests
from multiprocessing import Pool

URL = "https://jsonplaceholder.typicode.com/todos/1"

def fetch(_):
    resp = requests.get(URL)
    return resp.json()

def main():
    start = time.time()
    with Pool() as pool:
        results = pool.map(fetch, range(10))
    print(results)
    print("Multiprocessing waktu:", time.time() - start)

if __name__ == "__main__":
    main()

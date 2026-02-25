import requests
import time
import os

def test_analysis():
    url = "http://127.0.0.1:8000/analyze"
    pdf_path = "data/TSLA-Q2-2025-Update.pdf"
    
    if not os.path.exists(pdf_path):
        print(f"Error: {pdf_path} not found. Please ensure the sample PDF is in the data folder.")
        return

    print(f"Uploading {pdf_path} for analysis...")
    with open(pdf_path, "rb") as f:
        files = {"file": ("sample.pdf", f, "application/pdf")}
        data = {"query": "What are the key financial highlights and risks for Tesla in Q2 2025?"}
        response = requests.post(url, files=files, data=data)

    if response.status_code == 200:
        res_json = response.json()
        task_id = res_json["task_id"]
        print(f"Analysis started. Task ID: {task_id}")
        
        # Poll for result
        result_url = f"http://127.0.0.1:8000/result/{task_id}"
        print("Waiting for analysis to complete (this may take a minute)...")
        
        max_retries = 30
        for i in range(max_retries):
            res = requests.get(result_url)
            if res.status_code == 200:
                data = res.json()
                if data["status"] == "completed":
                    print("\n--- Analysis Result ---")
                    print(data["analysis"])
                    return
                else:
                    print(f"Status: {data['status']}... ({i+1}/{max_retries})")
            time.sleep(10)
        
        print("Timed out waiting for result.")
    else:
        print(f"Error: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    test_analysis()

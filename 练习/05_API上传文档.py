"""
05_API上传文档.py
目标：通过 API 将文档上传到知识库
"""
import requests

API_KEY = "dataset-MbXhtHYECesj8vWPQaaIv1fZ"
BASE_URL = "http://localhost/v1"
DATASET_ID = "ed9a2d0b-463b-4b59-9665-4ac8bb28c42e"
FILE_PATH = r"D:\tmp\ai\RuyiDify\exercises\波洛的推理笔记.md"

HEADERS = {"Authorization": f"Bearer {API_KEY}"}

print("=" * 50)
print("📤 API 方式上传文档")
print("=" * 50)

with open(FILE_PATH, "rb") as f:
    files = {"file": ("波洛的推理笔记.md", f, "text/markdown")}
    data = {"doc_form": "text_model", "process_rule_mode": "automatic"}
    
    resp = requests.post(
        f"{BASE_URL}/datasets/{DATASET_ID}/document/create-by-file",
        headers=HEADERS,
        data=data,
        files=files,
        timeout=30,
    )

print(f"状态码: {resp.status_code}")
if resp.status_code == 200:
    result = resp.json()
    print(f"✅ 上传成功！")
    print(f"   Batch ID: {result.get('batch')}")
    
    # 轮询索引状态
    import time
    for i in range(30):
        r2 = requests.get(
            f"{BASE_URL}/datasets/{DATASET_ID}/documents",
            headers=HEADERS,
            params={"batch": result.get("batch")},
            timeout=10,
        )
        docs = r2.json().get("data", [])
        if docs:
            status = docs[0].get("indexing_status", "")
            print(f"   第{i+1}次查询: {status}")
            if status == "completed":
                print(f"✅ 文档 '{docs[0]['name']}' 索引完成！")
                break
            elif status == "error":
                print(f"❌ 索引失败: {docs[0].get('error')}")
                break
        time.sleep(1)
else:
    print(f"❌ 上传失败: {resp.text}")

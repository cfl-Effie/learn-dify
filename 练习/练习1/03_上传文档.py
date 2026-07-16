"""
03_上传文档.py
目标：将新的接口文档上传到「零基础AI编程」知识库
"""

import requests
import json

# ========== 配置 ==========
API_KEY = "dataset-MbXhtHYECesj8vWPQaaIv1fZ"
BASE_URL = "http://localhost/v1"
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
}

DATASET_ID = "ed9a2d0b-463b-4b59-9665-4ac8bb28c42e"
FILE_PATH = r"D:\tmp\ai\RuyiDify\RuyiDify-v0.1.0\项目文档库\知识库源码分析\Dify 知识库接口文档.md"


def upload_document():
    """通过文件上传文档到知识库"""
    print("=" * 60)
    print("  📤 上传文档到知识库")
    print("=" * 60)

    print(f"\n📂 文件: {FILE_PATH}")
    print(f"📚 目标知识库: 零基础AI编程 (ID: {DATASET_ID})")

    try:
        with open(FILE_PATH, "rb") as f:
            files = {"file": ("Dify 知识库接口文档.md", f, "text/markdown")}
            data = {
                "doc_form": "text_model",
                "process_rule_mode": "automatic",
            }

            print(f"\n📤 正在上传...")
            resp = requests.post(
                f"{BASE_URL}/datasets/{DATASET_ID}/document/create-by-file",
                headers=HEADERS,
                data=data,
                files=files,
                timeout=30,
            )

        print(f"📥 响应状态码: {resp.status_code}")

        if resp.status_code == 200:
            result = resp.json()
            batch = result.get("batch", "未知")
            print(f"\n✅ 上传成功！")
            print(f"📦 Batch ID: {batch}")
            print(f"⏳ 文档已进入索引队列，正在解析...")
            return batch
        else:
            print(f"\n❌ 上传失败: {resp.text}")
            return None

    except FileNotFoundError:
        print(f"\n❌ 找不到文件: {FILE_PATH}")
        return None
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        return None


def check_index_status(batch):
    """轮询文档的索引状态"""
    import time

    print(f"\n⏳ 轮询索引状态 (Batch: {batch})...")
    for i in range(30):
        resp = requests.get(
            f"{BASE_URL}/datasets/{DATASET_ID}/documents",
            headers=HEADERS,
            params={"batch": batch},
            timeout=10,
        )

        if resp.status_code == 200:
            docs = resp.json().get("data", [])
            if docs:
                doc = docs[0]
                status = doc.get("indexing_status", "unknown")
                name = doc.get("name", "")
                print(f"   第 {i+1} 次查询: {status}")
                if status == "completed":
                    print(f"\n✅ 文档 '{name}' 索引完成！")
                    print(f"   📄 文档 ID: {doc['id']}")
                    print(f"   📝 字数: {doc.get('word_count', 0):,}")
                    return True
                elif status == "error":
                    print(f"\n❌ 索引出错: {doc.get('error', '未知错误')}")
                    return False
        time.sleep(1)

    print("\n⏰ 轮询超时，请手动检查索引状态")
    return False


if __name__ == "__main__":
    batch = upload_document()
    if batch:
        check_index_status(batch)

    print("\n" + "=" * 60)
    print("  🎉 上传完成！")
    print("=" * 60)

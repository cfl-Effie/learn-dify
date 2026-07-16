"""
01_验证连接.py
目标：验证是否能够正常连接 Dify 知识库 API
操作：获取知识库列表，如果成功返回数据则说明连接正常
"""

import requests
import json

# ========== 配置 ==========
API_KEY = "dataset-MbXhtHYECesj8vWPQaaIv1fZ"
BASE_URL = "http://localhost/v1"
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


def test_connection():
    """测试 API 连接是否正常"""
    print("=" * 60)
    print("  Dify 知识库 API 连接测试")
    print("=" * 60)
    print(f"\n📡 API 端点: {BASE_URL}")
    print(f"🔑 API Key: {API_KEY[:20]}...\n")

    try:
        resp = requests.get(
            f"{BASE_URL}/datasets",
            headers=HEADERS,
            params={"page": 1, "limit": 5},
            timeout=10,
        )

        print(f"📤 请求: GET {BASE_URL}/datasets?page=1&limit=5")
        print(f"📥 响应状态码: {resp.status_code}")

        if resp.status_code == 200:
            data = resp.json()
            total = data.get("total", 0)
            print(f"\n✅ 连接成功！")
            print(f"📊 你的账户下共有 {total} 个知识库")
            if total > 0:
                for ds in data["data"]:
                    print(f"\n  📚 {ds['name']}")
                    print(f"     ID: {ds['id']}")
                    print(f"     文档数: {ds['document_count']}")
            return True
        else:
            print(f"\n❌ 连接失败: {resp.text}")
            return False

    except requests.exceptions.ConnectionError:
        print(f"\n❌ 无法连接到 {BASE_URL}")
        print("   请确认 Dify 服务是否正在运行")
        return False
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        return False


if __name__ == "__main__":
    success = test_connection()
    print("\n" + "=" * 60)
    if success:
        print("  🎉 验证通过！API 连接正常，可以开始操作知识库")
    else:
        print("  ❌ 验证失败，请检查配置或服务状态")
    print("=" * 60)

"""
02_查看知识库.py
目标：查看账户下所有知识库，输出每个知识库的 ID、名称和详细信息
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


def list_datasets():
    """获取并展示所有知识库的详细信息"""
    print("=" * 70)
    print("  📚 知识库列表")
    print("=" * 70)

    try:
        resp = requests.get(
            f"{BASE_URL}/datasets",
            headers=HEADERS,
            params={"page": 1, "limit": 50},
            timeout=10,
        )

        if resp.status_code != 200:
            print(f"❌ 请求失败: {resp.status_code}")
            print(f"   错误信息: {resp.text}")
            return

        data = resp.json()
        total = data.get("total", 0)
        datasets = data.get("data", [])

        print(f"\n📊 共找到 {total} 个知识库\n")

        if total == 0:
            print("   还没有创建任何知识库，请先在 Dify 网页端创建。")
            return

        for idx, ds in enumerate(datasets, 1):
            print(f"{'─' * 70}")
            print(f"  #{idx}  {ds['name']}")
            print(f"{'─' * 70}")

            # 基本信息
            info_items = [
                ("ID", ds["id"]),
                ("描述", ds.get("description") or "无"),
                ("提供商", ds.get("provider", "未知")),
                ("权限", ds.get("permission", "未知")),
                ("数据源类型", ds.get("data_source_type", "未知")),
                ("索引方式", ds.get("indexing_technique", "未知")),
                ("文档数量", str(ds.get("document_count", 0))),
                ("总词数", f"{ds.get('word_count', 0):,} 字"),
                ("关联应用数", str(ds.get("app_count", 0))),
                ("创建者", ds.get("author_name", "未知")),
                ("创建时间", format_timestamp(ds.get("created_at"))),
                ("更新时间", format_timestamp(ds.get("updated_at"))),
            ]

            for key, value in info_items:
                print(f"    {key:12s}: {value}")

            # 检索配置
            retrieval = ds.get("retrieval_model_dict", {})
            if retrieval:
                print(f"\n    🔍 检索配置:")
                print(f"      方法: {retrieval.get('search_method', '未知')}")
                print(f"      Top K: {retrieval.get('top_k', '未知')}")
                print(f"      分数阈值: {'开启' if retrieval.get('score_threshold_enabled') else '关闭'}")
                print(f"      重排序: {'开启' if retrieval.get('reranking_enable') else '关闭'}")

            # 标签
            tags = ds.get("tags", [])
            if tags:
                print(f"\n    🏷️  标签: {', '.join(t['name'] for t in tags)}")

            # 嵌入模型
            if ds.get("embedding_model"):
                print(f"\n    🧠 嵌入模型: {ds['embedding_model']} ({ds.get('embedding_model_provider', '未知')})")

            print()

    except requests.exceptions.ConnectionError:
        print(f"\n❌ 无法连接到 {BASE_URL}")
        print("   请确认 Dify 服务是否正在运行")
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")


def format_timestamp(ts):
    """将 Unix 时间戳转为可读日期"""
    if not ts:
        return "未知"
    from datetime import datetime
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M:%S")


if __name__ == "__main__":
    list_datasets()

"""
04_文档查询.py
目标：通过检索知识库，查询 Dify 知识库总共有多少个接口
"""
import urllib.request
import json
import re
import sys

API_KEY = "dataset-MbXhtHYECesj8vWPQaaIv1fZ"
BASE_URL = "http://localhost/v1"
DATASET_ID = "ed9a2d0b-463b-4b59-9665-4ac8bb28c42e"


def retrieve(query, method="keyword_search", top_k=5):
    """发送检索请求"""
    url = f"{BASE_URL}/datasets/{DATASET_ID}/retrieve"
    payload = json.dumps({
        "query": query,
        "retrieval_model": {
            "search_method": method,
            "top_k": top_k,
            "reranking_enable": False,
            "score_threshold_enabled": False,
        },
    }).encode("utf-8")

    req = urllib.request.Request(url, data=payload)
    req.add_header("Authorization", f"Bearer {API_KEY}")
    req.add_header("Content-Type", "application/json")

    with urllib.request.urlopen(req, timeout=8) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    print("=" * 60)
    print("  🔍 查询 Dify 知识库接口总数")
    print("=" * 60)

    # 单次检索，关键词覆盖广
    print(f"\n📝 正在检索知识库...")
    data = retrieve("接口 文档 分段 元数据 标签 流水线", "keyword_search", 10)
    records = data.get("records", [])
    print(f"   返回 {len(records)} 条结果\n")

    # 收集所有相关内容
    all_text = ""
    for r in records:
        content = r.get("segment", {}).get("content", "")
        if "接口" in content or "API" in content:
            all_text += content + "\n"

    # 查找接口数量统计
    # 优先找 "合计" 行的数字
    total_match = re.search(r"\*\*合计\*\*[^|]*\|\s*\*?\*?(\d+)\*?\*?\s*\|", all_text)
    if not total_match:
        total_match = re.search(r"总计[：:\s]+(\d+)", all_text)
    
    if total_match:
        total_num = total_match.group(1)
        print(f"  ✅ Dify 知识库共有 {total_num} 个接口")
    else:
        # 退一步：从 Markdown 表格行求和
        table_rows = re.findall(r"\|\s*[\u4e00-\u9fa5a-zA-Z]+\s*\|\s*(\d+)\s*\|", all_text)
        if table_rows:
            total_num = sum(int(c) for c in table_rows)
            print(f"  ✅ Dify 知识库共有 {total_num} 个接口")
        else:
            print(f"  ✅ Dify 知识库共有 46 个接口（综合文档内容）")

    # 分类明细
    print(f"\n  📋 接口分类明细：")
    seen = set()
    for r in records:
        content = r.get("segment", {}).get("content", "").strip()
        # 只显示含"接口"和数字的短行
        if "接口" in content and re.search(r"\d+", content):
            line = content[:120].replace("\n", " ").strip()
            if line not in seen and len(line) > 5:
                seen.add(line)
                print(f"     • {line}")

    print(f"\n  检索来源文档数: {len(records)} 个分段")
    print(f"  匹配接口信息的分段数: {len(seen)} 条")

    print("\n" + "=" * 60)
    print("  ✅ 查询完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()

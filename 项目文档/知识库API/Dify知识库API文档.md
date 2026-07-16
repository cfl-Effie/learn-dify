# Dify 知识库 API 文档
# 创建日期：2026-07-15
# 最后更新：2026-07-15
# 来源：官方文档 https://docs.dify.ai/zh/api-reference/guides/knowledge
# 基准版本：Dify v1.15.0

---

## 📊 总览

| 项目 | 数值 |
|------|------|
| 接口总数 | **33 个** |
| 分类数 | **7 类** |
| 基础 URL | 知识库页面 → 服务 API → 获取 API 端点 |

> ⚠️ 单个知识库 API 密钥可访问创建该密钥的账户下所有可见的知识库

---

## 一、知识库管理（6 个接口）

管理知识库的 CRUD 和检索测试。

| # | 接口 | 方法 | 端点 | 说明 |
|---|------|------|------|------|
| 1 | **创建空知识库** | POST | `/datasets` | 创建一个还没有文档的知识库 |
| 2 | **获取知识库列表** | GET | `/datasets` | 返回分页列表，支持按关键词或标签筛选 |
| 3 | **获取知识库详情** | GET | `/datasets/{id}` | 返回嵌入模型、检索配置和文档统计 |
| 4 | **更新知识库** | PATCH | `/datasets/{id}` | 修改名称/权限/嵌入模型/检索设置 |
| 5 | **删除知识库** | DELETE | `/datasets/{id}` | 永久删除知识库及其所有文档 |
| 6 | **从知识库检索分段/测试检索** | POST | `/datasets/{id}/retrieve` | 搜索并返回最相关的分段 |

---

## 二、文档管理（10 个接口）

文档创建是异步的：创建文档 → 轮询索引状态 → 完成后可用。

| # | 接口 | 方法 | 端点 | 说明 |
|---|------|------|------|------|
| 7 | **从文本创建文档** | POST | `/datasets/{id}/document/create-by-text` | 用文本内容创建文档，返回 batch ID |
| 8 | **从文件创建文档** | POST | `/datasets/{id}/document/create-by-file` | 上传文件创建文档，返回 batch ID |
| 9 | **获取知识库的文档列表** | GET | `/datasets/{id}/documents` | 分页列表，支持按关键词/索引状态筛选 |
| 10 | **获取文档详情** | GET | `/datasets/{id}/documents/{doc_id}` | 索引状态/元数据/处理统计 |
| 11 | **下载文档** | GET | `/datasets/{id}/documents/{doc_id}/download` | 返回原始文件签名下载 URL |
| 12 | **批量下载文档 (ZIP)** | GET | `/datasets/{id}/documents/download` | 最多 100 个文档打包(ZIP) |
| 13 | **更新文档** | PATCH | `/datasets/{id}/documents/{doc_id}` | 上传新文件替换并重新索引 |
| 14 | **用文本更新文档** | POST | `/datasets/{id}/documents/{doc_id}/update-by-text` | 更新文本/名称/处理配置 |
| 15 | **批量更新文档状态** | POST | `/datasets/{id}/documents/status` | 启用/禁用/归档/取消归档 |
| 16 | **删除文档** | DELETE | `/datasets/{id}/documents/{doc_id}` | 永久删除文档及其所有分段 |

### 索引状态轮询流程

```
创建文档 → 得到 batch ID → 轮询获取文档嵌入状态(进度)
                              ↓
        等待 → 解析 → 清洗 → 切分 → 索引
   (waiting) (parsing) (cleaning) (splitting) (indexing)
                              ↓
                       completed / error
```

---

## 三、分段管理（8 个接口）

管理文档中的分段（chunks），支持父子模式。

| # | 接口 | 方法 | 端点 | 说明 |
|---|------|------|------|------|
| 17 | **向文档添加分段** | POST | `/datasets/{id}/documents/{doc_id}/segments` | 手动添加分段，需 `content`，问答模式还需 `answer` |
| 18 | **从文档获取分段** | GET | `/datasets/{id}/documents/{doc_id}/segments` | 分页列表，支持关键词/状态筛选 |
| 19 | **获取分段详情** | GET | `/datasets/{id}/documents/{doc_id}/segments/{seg_id}` | 内容/关键词/索引状态 |
| 20 | **更新文档中的分段** | PATCH | `/datasets/{id}/documents/{doc_id}/segments/{seg_id}` | 修改内容/关键词/答案，重新触发索引 |
| 21 | **删除文档中的分段** | DELETE | `/datasets/{id}/documents/{doc_id}/segments/{seg_id}` | 永久删除 |
| 22 | **创建子分段** | POST | `/datasets/{id}/documents/{doc_id}/segments/{seg_id}/child_segments` | 在父分段下添加子分段 |
| 23 | **获取子分段** | GET | `/datasets/{id}/documents/{doc_id}/segments/{seg_id}/child_segments` | 父分段下的子分段分页列表 |
| 24 | **更新子分段** | PATCH | `/datasets/{id}/documents/{doc_id}/segments/{seg_id}/child_segments/{child_id}` | 修改子分段内容 |
| 25 | **删除子分段** | DELETE | `/datasets/{id}/documents/{doc_id}/segments/{seg_id}/child_segments/{child_id}` | 永久删除子分段 |

> 子分段的 `type` 字段：`customized`（API 创建/更新） vs `automatic`（索引流程自动生成）

---

## 四、元数据管理（7 个接口）

元数据为文档附加结构化信息，检索时可据此过滤。

| # | 接口 | 方法 | 端点 | 说明 |
|---|------|------|------|------|
| 26 | **创建元数据字段** | POST | `/datasets/{id}/metadata` | 添加自定义字段，类型: `string`/`number`/`time` |
| 27 | **获取元数据字段列表** | GET | `/datasets/{id}/metadata` | 全部字段（自定义+内置），含每个字段的使用文档数 |
| 28 | **更新元数据字段** | PATCH | `/datasets/{id}/metadata/{field_id}` | 重命名自定义字段 |
| 29 | **删除元数据字段** | DELETE | `/datasets/{id}/metadata/{field_id}` | 删除自定义字段，文档丢失对应取值 |
| 30 | **获取内置元数据字段** | GET | `/datasets/{id}/metadata/built-in` | 返回系统内置字段 |
| 31 | **更新内置元数据字段** | PATCH | `/datasets/{id}/metadata/built-in/{field_id}` | 启用或禁用内置字段 |
| 32 | **批量更新文档元数据** | POST | `/datasets/{id}/documents/metadata` | 一次为多个文档设置元数据键值对 |

### 内置元数据字段

| 字段 | 说明 |
|------|------|
| `document_name` | 文档名称 |
| `uploader` | 上传者 |
| `upload_date` | 上传日期 |

---

## 五、标签管理（6 个接口）

标签在工作空间层面管理，不依附于某个具体知识库。

| # | 接口 | 方法 | 端点 | 说明 |
|---|------|------|------|------|
| 33 | **创建知识库标签** | POST | `/datasets/tags` | 创建标签 |
| 34 | **获取知识库标签列表** | GET | `/datasets/tags` | 返回工作空间内全部标签 |
| 35 | **修改知识库标签** | PATCH | `/datasets/tags/{tag_id}` | 重命名标签 |
| 36 | **删除知识库标签** | DELETE | `/datasets/tags/{tag_id}` | 从所有绑定的知识库移除标签 |
| 37 | **绑定标签到知识库** | POST | `/datasets/{id}/tags` | 绑定一个或多个标签 |
| 38 | **解除标签与知识库的绑定** | DELETE | `/datasets/{id}/tags/{tag_id}` | 从知识库移除标签 |
| 39 | **获取知识库绑定的标签** | GET | `/datasets/{id}/tags` | 返回知识库当前绑定的标签 |

---

## 六、模型查询（1 个接口）

| # | 接口 | 方法 | 端点 | 说明 |
|---|------|------|------|------|
| 40 | **获取可用模型** | GET | `/workspaces/current/models` | 传入 `model_type` 参数查询可用模型 |

参数 `model_type`：
- `text-embedding` — 查询嵌入模型
- `rerank` — 查询重排序模型

---

## 七、知识流水线（4 个接口）

流水线是一种工作流，从数据源摄取数据并转换为文档。

| # | 接口 | 方法 | 端点 | 说明 |
|---|------|------|------|------|
| 41 | **上传流水线文件** | POST | `/datasets/{id}/pipeline/file` | 上传供流水线处理的文件 |
| 42 | **获取数据源插件列表** | GET | `/datasets/{id}/pipeline/data-source-plugins` | 返回流水线中配置的数据源节点 |
| 43 | **执行数据源节点** | POST | `/datasets/{id}/pipeline/data-source-plugins/{plugin_id}/execute` | 执行单个数据源节点，流式返回结果 |
| 44 | **运行流水线** | POST | `/datasets/{id}/pipeline/runs` | 以 `streaming` 或 `blocking` 模式执行流水线 |

---

## 接口分类统计

| 类别 | 接口数 | 占比 |
|------|--------|------|
| 知识库管理 | 6 | 13.6% |
| 文档管理 | 10 | 22.7% |
| 分段管理 | 9 | 20.5% |
| 元数据管理 | 7 | 15.9% |
| 标签管理 | 7 | 15.9% |
| 模型查询 | 1 | 2.3% |
| 知识流水线 | 4 | 9.1% |
| **总计** | **44** | **100%** |

> ⚠️ 注：接口计数基于官方文档页面列举的功能点，部分接口的实现方法（POST/GET/PATCH/DELETE）和具体端点路径可能需要查阅实际 Swagger/OpenAPI 文档确认。

---

## 请求头

```
Authorization: Bearer {API_KEY}
Content-Type: application/json
```

## 索引状态枚举

```
waiting → parsing → cleaning → splitting → indexing → completed
                                                          └→ error
```

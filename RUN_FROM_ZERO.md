# 从零运行说明

这份说明用于把项目交给别人后，从一台新机器重新安装依赖、构建无 embedding 的 GraphRAG 索引，并运行问答。

## 1. 准备环境

推荐使用 Windows + PowerShell + Python 3.10/3.11 64-bit。不要用 32-bit Python，否则 `pyarrow` 可能装不上，无法直接读取 parquet。

安装 `uv`：

```powershell
python -m pip install -U pip
python -m pip install uv
```

安装 agent 运行依赖：

```powershell
cd D:\AFAC4
python -m pip install -r requirements.txt
```

## 2. 准备模型 Key

不要把真实 `.env` 发给别人。交付代码时只保留 `.env.example`，让对方复制后填写自己的 Key：

```powershell
cd D:\AFAC4
Copy-Item .env.example .env
notepad .env
```

`.env` 至少需要：

```env
DASHSCOPE_API_KEY=自己的 DashScope Key
MODEL_NAME=qwen-plus
API_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
```

## 3. 准备数据

需要包含这些目录：

```text
data/raw_dataset/questions/group_a/
data/processed_mineru_vlm/
graphrag/
graphrag_workspace_processed_mineru_vlm/
```

其中 `data/processed_mineru_vlm/<domain>/<doc_id>/` 是 MinerU VLM 解析后的 Markdown、JSON、图片等结果。

如果别人只需要直接跑问答，也可以把已经生成好的 `graphrag_workspace_processed_mineru_vlm/output/` 一起发过去。  
如果要从零重建索引，就保留 `graphrag_workspace_processed_mineru_vlm/input/`，然后执行第 4 步。

## 4. 从零构建 GraphRAG 索引

先把 MinerU 表格 HTML 转成更适合检索的 Markdown 表格和键值对：

```powershell
cd D:\AFAC4
python .\graphrag_workspace_processed_mineru_vlm\normalize_input_tables.py
```

再运行无 embedding 的 GraphRAG 索引：

```powershell
cd D:\AFAC4\graphrag
uv run --package graphrag python ..\graphrag_workspace_processed_mineru_vlm\run_no_embedding_index.py
cd D:\AFAC4
```

这个索引配置在：

```text
graphrag_workspace_processed_mineru_vlm/settings.yaml
```

确认里面保持：

```yaml
embedding_models: {}
```

并且 workflows 里不要出现 embedding 相关任务。`run_no_embedding_index.py` 也会在运行时检查，如果配置了 embedding 会直接报错。

## 5. 生成 GraphRAG JSON 缓存

如果对方 Python 里能安装 `pandas + pyarrow`，agent 可以直接读 parquet。为了更稳，建议索引完成后生成一次 JSON 缓存：

```powershell
cd D:\AFAC4\graphrag
uv run --package graphrag python ..\scripts\build_retrieval_cache.py
cd D:\AFAC4
```

生成文件：

```text
graphrag_workspace_processed_mineru_vlm/output/retrieval_cache.json
```

## 6. 不调用 LLM 的检索自测

先验证 BM25 + GraphRAG 混合检索是否正常：

```powershell
cd D:\AFAC4
python .\scripts\smoke_retrieval.py
```

正常会看到类似：

```text
hybrid_chunks=24
bm25_chunks=9
graphrag_chunks=15
```

## 7. 试跑 1 题

这一步会调用 LLM，但不会调用 embedding model：

```powershell
cd D:\AFAC4
python .\agent\run.py --split A --limit 1 --workers 1
```

## 8. 全量运行

```powershell
cd D:\AFAC4
python .\agent\run.py --split A --workers 4
```

输出文件在：

```text
output/results_a.json
output/predictions_with_proof_a.json
output/submission_a.csv
```

## 9. B 组或其他题目

当前 `config/config.yaml` 中题目目录是：

```yaml
questions_dir: "data/raw_dataset/questions/group_a"
```

如果要跑 B 组，先把这里改成 B 组题目目录，然后运行：

```powershell
python .\agent\run.py --split B --workers 4
```

## 10. 常见问题

如果 `pyarrow` 安装失败，优先确认 Python 是 64-bit。32-bit Python 在 Windows 上经常没有可用 wheel。

如果 GraphRAG 报 embedding 相关错误，检查 `settings.yaml` 中是否误加了 `embedding_models` 或 embedding workflow。

如果问答没有读到 GraphRAG，检查这些文件是否存在：

```text
graphrag_workspace_processed_mineru_vlm/output/documents.parquet
graphrag_workspace_processed_mineru_vlm/output/text_units.parquet
graphrag_workspace_processed_mineru_vlm/output/entities.parquet
graphrag_workspace_processed_mineru_vlm/output/relationships.parquet
```

如果别人不想重建索引，就把整个 `graphrag_workspace_processed_mineru_vlm/output/` 一起发过去。

# data

当前主流程只读取两类数据：

- `raw_dataset/questions/group_a/`：A 组题目 JSON。
- `processed_mineru_vlm/`：MinerU VLM 解析结果，包含 `chunks.jsonl`、`full.md`、layout 和图片等材料。

`processed_mineru_vlm/` 是 GraphRAG 的唯一文档来源。运行时会按题目里的 `domain` 和 `doc_ids` 定位到：

```text
data/processed_mineru_vlm/<domain>/<doc_id>/
```

旧的 PyMuPDF4LLM 解析目录不再使用。

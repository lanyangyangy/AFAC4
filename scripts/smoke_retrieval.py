from __future__ import annotations

import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agent.agent import FinancialQAAgent


def main() -> int:
    question = {
        "qid": "smoke_table_retrieval",
        "domain": "financial_contracts",
        "doc_ids": ["text01"],
        "question": "发行金额、发行人、主承销商、信用评级结果是什么？",
        "options": {},
        "answer_format": "mcq",
        "type": "single",
    }

    agent = FinancialQAAgent()
    documents = []
    for doc_id in question["doc_ids"]:
        content = agent._read_document(question["domain"], doc_id)
        documents.append((doc_id, f"{question['domain']}/{doc_id}", content))

    chunks = agent.retriever.retrieve(question, documents)
    bm25_count = sum("bm25:" in item.source for item in chunks)
    graphrag_count = sum("graphrag:" in item.source for item in chunks)

    print(f"hybrid_chunks={len(chunks)}")
    print(f"bm25_chunks={bm25_count}")
    print(f"graphrag_chunks={graphrag_count}")

    if not chunks or bm25_count == 0 or graphrag_count == 0:
        raise SystemExit("smoke retrieval failed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

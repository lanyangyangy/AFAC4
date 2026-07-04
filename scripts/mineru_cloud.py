"""MinerU cloud API client used by the PDF preprocessing script."""

from __future__ import annotations

import io
import os
import time
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import requests


DEFAULT_BASE_URL = "https://mineru.net/api/v4"
FINISHED_STATES = {"done", "failed"}


class MinerUCloudError(RuntimeError):
    """Raised when MinerU cloud parsing cannot complete."""


@dataclass(frozen=True)
class MinerUCloudResult:
    status: str
    batch_id: str
    file_name: str
    zip_url: str | None


def load_env_file(path: str | Path = ".env") -> None:
    """Load simple KEY=VALUE entries from .env without overwriting environment."""
    env_path = Path(path)
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if key and key not in os.environ:
            os.environ[key] = _strip_env_value(value.strip())


def _strip_env_value(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


class MinerUCloudClient:
    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = DEFAULT_BASE_URL,
        session: Any | None = None,
        poll_interval: float = 5.0,
        max_polls: int = 720,
        timeout: int = 120,
        model_version: str = "pipeline",
        language: str = "ch",
        is_ocr: bool = False,
        enable_formula: bool = True,
        enable_table: bool = True,
    ) -> None:
        if not api_key:
            raise MinerUCloudError("MINERU_API_KEY is empty")

        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.poll_interval = poll_interval
        self.max_polls = max_polls
        self.timeout = timeout
        self.model_version = model_version
        self.language = language
        self.is_ocr = is_ocr
        self.enable_formula = enable_formula
        self.enable_table = enable_table

    def parse_pdf(
        self,
        pdf_path: str | Path,
        output_dir: str | Path,
        page_range: str | None = None,
    ) -> MinerUCloudResult:
        pdf = Path(pdf_path)
        target = Path(output_dir)
        batch_id, upload_url = self._request_upload_url(pdf, page_range=page_range)
        self._upload_file(upload_url, pdf)
        item = self._wait_for_result(batch_id, pdf.name)
        zip_url = _first_text(item, "full_zip_url", "zip_url", "result_url")
        if not zip_url:
            raise MinerUCloudError(f"MinerU cloud result has no zip URL for {pdf.name}")
        content = self._download_zip(zip_url)
        target.mkdir(parents=True, exist_ok=True)
        self._extract_zip(content, target)
        return MinerUCloudResult(
            status="ok",
            batch_id=batch_id,
            file_name=pdf.name,
            zip_url=zip_url,
        )

    def _request_upload_url(self, pdf: Path, page_range: str | None = None) -> tuple[str, str]:
        payload: dict[str, Any] = {
            "files": [{"name": pdf.name}],
            "model_version": self.model_version,
            "language": self.language,
            "enable_formula": self.enable_formula,
            "enable_table": self.enable_table,
        }
        if self.is_ocr:
            payload["files"][0]["is_ocr"] = True
        if page_range:
            payload["files"][0]["page_ranges"] = page_range

        response = self.session.post(
            f"{self.base_url}/file-urls/batch",
            headers=self._headers(),
            json=payload,
            timeout=self.timeout,
        )
        data = self._json_response(response, "request upload URL")
        batch_id = _require_text(data.get("data", {}), "batch_id")
        file_urls = data.get("data", {}).get("file_urls")
        if not isinstance(file_urls, list) or not file_urls:
            raise MinerUCloudError("MinerU cloud did not return upload URLs")
        upload_url = _extract_upload_url(file_urls[0])
        return batch_id, upload_url

    def _upload_file(self, upload_url: str, pdf: Path) -> None:
        with pdf.open("rb") as file_obj:
            response = self.session.put(upload_url, data=file_obj, timeout=self.timeout)
        if response.status_code not in {200, 201, 204}:
            raise MinerUCloudError(
                f"Failed to upload {pdf.name}: HTTP {response.status_code} {response.text}"
            )

    def _wait_for_result(self, batch_id: str, file_name: str) -> dict[str, Any]:
        for _ in range(self.max_polls):
            response = self.session.get(
                f"{self.base_url}/extract-results/batch/{batch_id}",
                headers=self._headers(),
                timeout=self.timeout,
            )
            data = self._json_response(response, "query batch result")
            results = data.get("data", {}).get("extract_result")
            if not isinstance(results, list) or not results:
                time.sleep(self.poll_interval)
                continue

            item = _find_result_item(results, file_name)
            state = str(item.get("state") or item.get("status") or "").lower()
            if state in {"failed", "fail"}:
                message = _first_text(item, "err_msg", "error", "message") or "unknown error"
                raise MinerUCloudError(f"MinerU cloud failed for {file_name}: {message}")
            if state in {"done", "success", "completed"}:
                return item
            time.sleep(self.poll_interval)

        raise MinerUCloudError(
            f"Timed out waiting for MinerU cloud batch {batch_id} after {self.max_polls} polls"
        )

    def _download_zip(self, zip_url: str) -> bytes:
        response = self.session.get(zip_url, timeout=self.timeout)
        if response.status_code != 200:
            raise MinerUCloudError(
                f"Failed to download MinerU result: HTTP {response.status_code} {response.text}"
            )
        return response.content

    def _extract_zip(self, content: bytes, output_dir: Path) -> None:
        try:
            with zipfile.ZipFile(io.BytesIO(content)) as zip_file:
                zip_file.extractall(output_dir)
        except zipfile.BadZipFile as exc:
            raise MinerUCloudError("MinerU result download is not a valid zip file") from exc

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "Accept": "*/*",
        }

    def _json_response(self, response: Any, action: str) -> dict[str, Any]:
        if response.status_code != 200:
            raise MinerUCloudError(
                f"Failed to {action}: HTTP {response.status_code} {response.text}"
            )
        try:
            data = response.json()
        except Exception as exc:
            raise MinerUCloudError(f"Failed to parse MinerU response while trying to {action}") from exc
        if not isinstance(data, dict):
            raise MinerUCloudError(f"Unexpected MinerU response while trying to {action}")
        if data.get("code") not in (0, "0", None):
            message = _first_text(data, "msg", "message", "error") or str(data)
            raise MinerUCloudError(f"MinerU cloud failed to {action}: {message}")
        return data


def _extract_upload_url(item: Any) -> str:
    if isinstance(item, str):
        return item
    if isinstance(item, dict):
        return _first_text(item, "url", "upload_url", "file_url") or ""
    raise MinerUCloudError("MinerU cloud returned an invalid upload URL item")


def _find_result_item(results: list[Any], file_name: str) -> dict[str, Any]:
    for item in results:
        if isinstance(item, dict) and item.get("file_name") == file_name:
            return item
    for item in results:
        if isinstance(item, dict):
            return item
    raise MinerUCloudError("MinerU cloud returned an invalid result item")


def _first_text(data: dict[str, Any], *keys: str) -> str | None:
    for key in keys:
        value = data.get(key)
        if isinstance(value, str) and value:
            return value
    return None


def _require_text(data: dict[str, Any], key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value:
        raise MinerUCloudError(f"MinerU cloud response is missing {key}")
    return value

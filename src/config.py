"""OCR 설정 관리 모듈"""

from pathlib import Path
from typing import Any, Dict, Optional
import yaml


class Config:
    """OCR 설정 클래스"""

    DEFAULTS: Dict[str, Any] = {
        "dpi": 300,
        "image_format": "png",
        "quality": 95,
        "enabled": True,
        "status_tracking": True,
        "pdf_directory": "data/pdfs",
        "ocr_ready_directory": "data/ocr_ready",
    }

    def __init__(self, config_file: str = "config.yaml"):
        self._cfg: Dict[str, Any] = dict(self.DEFAULTS)
        config_path = Path(config_file)
        if config_path.exists():
            with open(config_path, "r", encoding="utf-8") as f:
                loaded = yaml.safe_load(f) or {}
            self._cfg.update(loaded.get("ocr", {}))
            dl = loaded.get("download", {})
            if "pdf_directory" in dl:
                self._cfg["pdf_directory"] = dl["pdf_directory"]
            if "ocr_ready_directory" in dl:
                self._cfg["ocr_ready_directory"] = dl["ocr_ready_directory"]

    def get(self, key: str, default: Any = None) -> Any:
        return self._cfg.get(key, default)

    def get_download_config(self) -> Dict[str, Any]:
        return {
            "pdf_directory": self._cfg["pdf_directory"],
            "ocr_ready_directory": self._cfg["ocr_ready_directory"],
        }

    def get_ocr_config(self) -> Dict[str, Any]:
        return {k: v for k, v in self._cfg.items() if k not in ("pdf_directory", "ocr_ready_directory")}


_config: Optional[Config] = None


def get_config() -> Config:
    global _config
    if _config is None:
        _config = Config()
    return _config

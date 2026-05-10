# peti-ocr — OCR 파이프라인

**Workspace root**: `~/workspace/` (한 단계 위)
**역할**: peti 크롤러가 수집한 PDF를 300 DPI PNG 이미지로 변환

## 프로젝트 구조

```
ocr_runner.py      # CLI 진입점 (run / status / cleanup)
src/
├── pdf_handler.py  # PDFHandler: PDF → PNG 변환, 배치 처리
├── config.py       # OCR 설정 (dpi, format, 경로)
└── logger.py       # 로깅
```

## 자주 쓰는 명령

```bash
# PDF → PNG 변환 (peti 데이터 기준)
python ocr_runner.py run --input ../peti/data/searchThema/pdfs/

# 드라이런 (실제 변환 없이 목록만)
python ocr_runner.py run --input ../peti/data/searchThema/pdfs/ --dry-run

# 현황 확인
python ocr_runner.py status

# 오래된 데이터 정리 (30일 기준)
python ocr_runner.py cleanup --days 30
```

## 설정 (config.yaml)

```yaml
ocr:
  dpi: 300
  image_format: png
  quality: 95
  enabled: true
download:
  pdf_directory: data/pdfs
  ocr_ready_directory: data/ocr_ready
```

## 연관 리포지터리

- **peti** (`../peti/`): PDF 수집 크롤러 (입력 소스)

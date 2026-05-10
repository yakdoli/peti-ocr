#!/usr/bin/env python3
"""OCR 처리 CLI"""

import sys
from pathlib import Path

import click

sys.path.insert(0, str(Path(__file__).parent))
from src.pdf_handler import PDFHandler
from src.logger import setup_logger

logger = setup_logger("peti_ocr")


@click.group()
def cli() -> None:
    """peti-ocr: PDF → PNG 변환 파이프라인"""


@cli.command()
@click.option("--input", "input_dir", required=True, type=click.Path(exists=True), help="PDF 디렉토리")
@click.option("--output", "output_dir", default="data/ocr_ready", help="OCR 결과 디렉토리")
@click.option("--dry-run", is_flag=True, help="변환 없이 PDF 목록만 출력")
def run(input_dir: str, output_dir: str, dry_run: bool) -> None:
    """PDF 디렉토리를 읽어 OCR 준비 이미지(PNG)로 변환"""
    pdf_files = list(Path(input_dir).rglob("*.pdf"))
    logger.info(f"PDF 파일 {len(pdf_files)}개 발견: {input_dir}")

    if dry_run:
        for f in pdf_files:
            logger.info(f"  {f}")
        return

    handler = PDFHandler()
    results = handler.prepare_batch_for_ocr([str(f) for f in pdf_files])
    logger.info(f"완료: {results['successful']}개 성공, {results['failed']}개 실패")


@cli.command()
def status() -> None:
    """OCR 준비 완료 항목 현황 출력"""
    handler = PDFHandler()
    s = handler.get_ocr_status()
    logger.info(f"OCR 준비 항목: {s['total_ocr_ready']}개")
    for item in s["items"][:20]:
        logger.info(f"  {item['name']}: {item['pages']}페이지")


@cli.command()
@click.option("--days", default=30, help="지정 일수보다 오래된 데이터 삭제")
def cleanup(days: int) -> None:
    """오래된 OCR 데이터 정리"""
    handler = PDFHandler()
    deleted = handler.cleanup_old_ocr_data(days=days)
    logger.info(f"삭제 완료: {deleted}개 항목")


if __name__ == "__main__":
    cli()

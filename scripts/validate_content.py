#!/usr/bin/env python3
"""Validasi struktur materi Nalarin Learn tanpa dependensi pihak ketiga."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "katalog.json"
BOOKS = ROOT / "buku.json"
ALLOWED_BLOCKS = {
    "h", "heading", "text", "image", "callout", "video", "sim",
    "check", "example", "cheatsheet", "kuis", "alur",
    # hanya di pelajaran yang punya "pola"
    "bagian", "tanya", "tebak", "cerita", "lab", "alat", "nyata", "bertahap", "jebakan", "sisi", "svg",
}
SVG_ACTIVE = re.compile(r"<\s*(script|foreignObject)\b|\son[a-z]+\s*=|javascript\s*:|\b(?:href|src)=\"(?!#)", re.IGNORECASE)
VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
DANGEROUS_HTML = re.compile(
    r"<\s*(script|iframe|object|embed|form|input|button|base|meta)\b|"
    r"\bon[a-z]+\s*=|javascript\s*:",
    re.IGNORECASE,
)


class Validator:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"ERROR {where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"WARN  {where}: {message}")

    def read_json(self, path: Path, where: str):
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            self.error(where, f"file tidak ditemukan: {path.relative_to(ROOT)}")
        except (OSError, json.JSONDecodeError) as exc:
            self.error(where, f"JSON tidak dapat dibaca: {exc}")
        return None

    @staticmethod
    def is_external(path: str) -> bool:
        return urlparse(path).scheme in {"http", "https"} or path.startswith("//")

    def validate(self) -> int:
        catalog = self.read_json(CATALOG, "katalog")
        if not isinstance(catalog, dict) or not isinstance(catalog.get("bab"), list):
            self.error("katalog", 'struktur harus berupa objek dengan array "bab"')
            return self.finish()

        seen_ids: set[str] = set()
        for entry in catalog["bab"]:
            if not isinstance(entry, dict):
                self.error("katalog", "setiap item bab harus berupa objek")
                continue
            bab_id = entry.get("id")
            where = str(bab_id or "(tanpa id)")
            if not isinstance(bab_id, str) or not bab_id.strip():
                self.error("katalog", "ID bab harus berupa string yang tidak kosong")
                continue
            if bab_id in seen_ids:
                self.error(where, "ID bab duplikat di katalog")
                continue
            seen_ids.add(bab_id)

            folder = ROOT / "materi" / bab_id
            path = folder / "bab.json"
            data = self.read_json(path, where)
            if not isinstance(data, dict):
                continue

            lessons = data.get("lessons")
            if not isinstance(lessons, list):
                self.error(where, '"lessons" harus berupa array')
                continue

            lesson_ids: set[str] = set()
            for index, lesson in enumerate(lessons, start=1):
                lesson_where = f"{where} / pelajaran {index}"
                if not isinstance(lesson, dict):
                    self.error(lesson_where, "pelajaran harus berupa objek")
                    continue
                lesson_id = lesson.get("id")
                if not isinstance(lesson_id, str) or not lesson_id.strip():
                    self.error(lesson_where, 'field "id" wajib berupa string')
                elif lesson_id in lesson_ids:
                    self.error(lesson_where, f"ID pelajaran duplikat: {lesson_id}")
                else:
                    lesson_ids.add(lesson_id)

                script = lesson.get("skrip")
                if script and not (folder / "alat" / f"{script}.js").is_file():
                    self.error(lesson_where, f"alat/{script}.js tidak ditemukan")

                blocks = lesson.get("blocks", [])
                if not isinstance(blocks, list):
                    self.error(lesson_where, '"blocks" harus berupa array')
                    continue
                for block_index, block in enumerate(blocks, start=1):
                    block_where = f"{lesson_where} / blok {block_index}"
                    if not isinstance(block, dict):
                        self.error(block_where, "blok harus berupa objek")
                        continue
                    kind = block.get("type")
                    if kind not in ALLOWED_BLOCKS:
                        self.error(block_where, f"jenis blok tidak dikenal: {kind!r}")
                        continue

                    if kind == "check":
                        options = block.get("options")
                        if not isinstance(options, dict) or not options:
                            self.error(block_where, '"options" harus berupa objek berisi pilihan')
                        elif block.get("answer") not in options:
                            self.error(block_where, "jawaban tidak cocok dengan kunci pada options")
                        if not isinstance(block.get("question"), str):
                            self.error(block_where, '"question" wajib berupa string')

                    if kind == "example":
                        steps = block.get("steps", [])
                        if not isinstance(steps, list) or not all(isinstance(s, str) for s in steps):
                            self.error(block_where, '"steps" harus berupa array teks; objek tampil sebagai "[object Object]"')

                    if kind == "alur":
                        items = block.get("items")
                        if not isinstance(items, list) or len(items) < 2 or not all(isinstance(x, dict) and isinstance(x.get("html"), str) for x in items):
                            self.error(block_where, '"items" harus berupa array berisi paling sedikit dua {"html": …}')

                    if kind == "video" and not VIDEO_ID.fullmatch(str(block.get("youtube", ""))):
                        self.error(block_where, "ID video YouTube harus terdiri dari 11 karakter valid")

                    if kind in {"image", "sim"}:
                        src = block.get("src")
                        if not isinstance(src, str) or not src.strip():
                            self.error(block_where, '"src" wajib diisi')
                        elif not self.is_external(src) and not src.startswith("/"):
                            asset_path = (folder / src).resolve()
                            materi_root = (ROOT / "materi").resolve()
                            if not asset_path.is_relative_to(materi_root):
                                self.error(block_where, "path aset keluar dari folder materi")
                            elif not asset_path.is_file():
                                self.error(block_where, f"aset tidak ditemukan: {src}")

                    self.validate_box(block, block_where, folder, lesson)

                    for field in ("html", "question", "hint", "explanation", "answer", "caption", "note"):
                        value = block.get(field)
                        if isinstance(value, str) and DANGEROUS_HTML.search(value):
                            self.warn(block_where, f'field "{field}" mengandung markup/atribut yang perlu ditinjau; runtime akan menyaring HTML')

            catalog_lessons = entry.get("lessons")
            if isinstance(catalog_lessons, list):
                catalog_ids = [x.get("id") for x in catalog_lessons if isinstance(x, dict)]
                if catalog_ids and catalog_ids != [x.get("id") for x in lessons if isinstance(x, dict)]:
                    self.warn(where, "daftar pelajaran katalog berbeda dari bab.json; jalankan buat-katalog.py")

            quizzes = data.get("kuis", entry.get("kuis", []))
            if isinstance(quizzes, list):
                for quiz in quizzes:
                    if not isinstance(quiz, dict) or not isinstance(quiz.get("path"), str):
                        self.error(where, "setiap kuis harus memiliki field path")
                        continue
                    quiz_path = ROOT / "Kuis" / quiz["path"]
                    if not quiz_path.is_file():
                        self.warn(where, f"file kuis tidak ditemukan: Kuis/{quiz['path']}")

        self.validate_books(catalog["bab"])
        return self.finish()

    def validate_box(self, block: dict, where: str, folder: Path, lesson: dict) -> None:
        """Kotak gaya baru: gambar dan simulasinya ada, dan SVG yang ditanam tidak bisa menjalankan skrip."""
        kind = block["type"]
        if kind in {"tebak", "lab", "alat", "bertahap", "bagian"} and not lesson.get("pola"):
            self.error(where, f'blok {kind!r} hanya untuk pelajaran yang punya "pola"')
        parts = [block, *block.get("panel", []), *block.get("items", []), *block.get("tahap", [])]
        for part in (x for x in parts if isinstance(x, dict)):
            if SVG_ACTIVE.search(str(part.get("svg", ""))):
                self.error(where, "SVG berisi skrip atau memuat berkas lain")
            if kind in {"cerita", "nyata", "lab", "svg"} and part.get("src") and not (folder / part["src"]).is_file():
                self.error(where, f"gambar tidak ditemukan: {part['src']}")
        if kind == "tebak" and not (isinstance(block.get("benar"), int) and 0 <= block["benar"] < len(block.get("options") or [])):
            self.error(where, '"benar" harus menunjuk salah satu pilihan')
        if kind == "lab" and not (folder / "sim" / f"{block.get('nama')}.html").is_file():
            self.error(where, f"sim/{block.get('nama')}.html belum dibuat; jalankan node scripts/bangun.js")

    def validate_books(self, chapters: list) -> None:
        """Halaman bab Kelas 7-12 wajib punya tombol unduh buku, jadi mapelnya harus ada di buku.json. Bab TKA tidak."""
        data = self.read_json(BOOKS, "buku.json")
        books = data.get("buku") if isinstance(data, dict) else None
        if not isinstance(books, list):
            self.error("buku.json", 'struktur harus berupa objek dengan array "buku"')
            return
        for book in books:
            if not str(book.get("url", "")).startswith("https://") or not isinstance(book.get("mb"), int):
                self.error("buku.json", f'{book.get("mapel")} Kelas {book.get("kelas")}: perlu "url" https dan "mb" bilangan bulat')
        available = {(f'Kelas {book.get("kelas")}', book.get("mapel")) for book in books}
        needed = {(c.get("kelas"), c.get("mapel")) for c in chapters if isinstance(c, dict) and str(c.get("kelas")).startswith("Kelas ")}
        for kelas, mapel in sorted(needed - available, key=str):
            self.error(f"{kelas} {mapel}", "belum ada bukunya di buku.json, tombol unduh tidak akan muncul")

    def finish(self) -> int:
        for message in self.errors:
            print(message)
        for message in self.warnings:
            print(message)
        print(f"\nHasil validasi: {len(self.errors)} error, {len(self.warnings)} peringatan.")
        return 1 if self.errors else 0


if __name__ == "__main__":
    sys.exit(Validator().validate())

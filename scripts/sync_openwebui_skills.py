#!/usr/bin/env python3
"""Đồng bộ các skill trong thư mục skills/ sang Open WebUI (Workspace → Skills).

Mỗi thư mục skills/<id>/ có SKILL.md là một skill; id trên Open WebUI = tên thư mục.
Toàn bộ file trong thư mục (SKILL.md, references/...) được gửi lên và thay thế bộ file cũ;
Open WebUI tự lưu lịch sử phiên bản nên có thể xem lại hoặc khôi phục bản trước.

Biến môi trường:
  OPENWEBUI_URL      ví dụ https://open-webui.ebomb.edu.vn
  OPENWEBUI_API_KEY  API key (sk-...) của tài khoản có quyền sửa skill

Dùng:
  python3 scripts/sync_openwebui_skills.py            # đồng bộ tất cả skill
  python3 scripts/sync_openwebui_skills.py --dry-run  # chỉ so sánh, không ghi
  python3 scripts/sync_openwebui_skills.py employee-erp
"""

import argparse
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
IGNORED_NAMES = {".DS_Store", "Thumbs.db"}


class ApiError(Exception):
    pass


def api(method, path, body=None, raw_response=False):
    url = os.environ["OPENWEBUI_URL"].rstrip("/") + "/api/v1/skills" + path
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": "Bearer " + os.environ["OPENWEBUI_API_KEY"],
        "Content-Type": "application/json",
        "Accept": "*/*" if raw_response else "application/json",
    })
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        detail = e.read().decode(errors="replace")[:500]
        raise ApiError(f"{method} {path} -> HTTP {e.code}: {detail}") from None
    if raw_response:
        return raw
    return json.loads(raw) if raw else None


def parse_frontmatter(text):
    """Lấy name/description từ frontmatter YAML đơn giản (mỗi khoá một dòng)."""
    meta = {}
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return meta
    for line in lines[1:]:
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip().strip('"').strip("'")
    return meta


def local_files(skill_dir):
    files = []
    for path in sorted(skill_dir.rglob("*")):
        rel = path.relative_to(skill_dir)
        if not path.is_file() or any(part.startswith(".") or part in IGNORED_NAMES for part in rel.parts):
            continue
        raw = path.read_bytes()
        try:
            files.append({"path": rel.as_posix(), "content": raw.decode("utf-8")})
        except UnicodeDecodeError:
            if rel.as_posix() == "SKILL.md":
                raise SystemExit(f"{skill_dir.name}: SKILL.md phải là UTF-8")
            files.append({"path": rel.as_posix(), "content": base64.b64encode(raw).decode(), "encoding": "base64"})
    return files


def remote_files(skill_id):
    """Nội dung từng file của phiên bản hiện tại trên Open WebUI, cùng dạng với local_files()."""
    listing = api("GET", f"/id/{skill_id}/files") or {}
    version_id = listing.get("version_id", "")
    result = {}
    for item in listing.get("files", []):
        query = urllib.parse.urlencode({"path": item["path"], "version_id": version_id})
        raw = api("GET", f"/id/{skill_id}/files/content?{query}", raw_response=True) or b""
        if item.get("encoding") == "base64":
            result[item["path"]] = base64.b64encode(raw).decode()
        else:
            result[item["path"]] = raw.decode("utf-8", errors="replace")
    return result


def commit_message():
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%h %s"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.strip()
        return f"Sync từ GitHub: {out}" if out else "Sync từ GitHub"
    except (OSError, subprocess.CalledProcessError):
        return "Sync từ GitHub"


def sync_skill(skill_dir, dry_run):
    skill_id = skill_dir.name
    files = local_files(skill_dir)
    skill_md = next(f["content"] for f in files if f["path"] == "SKILL.md")
    meta = parse_frontmatter(skill_md)
    name = meta.get("name") or skill_id
    description = meta.get("description", "")

    existing = api("GET", f"/id/{skill_id}")
    if existing is None:
        print(f"[{skill_id}] chưa có trên Open WebUI -> tạo mới ({len(files)} file)")
        if not dry_run:
            api("POST", "/create", {"id": skill_id, "name": name, "description": description, "files": files})
            print(f"[{skill_id}] đã tạo. Skill mới chỉ chủ sở hữu thấy, vào Open WebUI để chia sẻ nếu cần.")
        return

    remote = remote_files(skill_id)
    local = {f["path"]: f["content"] for f in files}
    added = sorted(set(local) - set(remote))
    removed = sorted(set(remote) - set(local))
    changed = sorted(p for p in set(local) & set(remote) if local[p] != remote[p])
    meta_changed = existing.get("name") != name or (existing.get("description") or "") != description

    if not (added or removed or changed or meta_changed):
        print(f"[{skill_id}] không có thay đổi")
        return
    for label, paths in (("thêm", added), ("sửa", changed), ("xoá", removed)):
        for p in paths:
            print(f"[{skill_id}]   {label}: {p}")
    if meta_changed:
        print(f"[{skill_id}]   sửa: name/description")
    if dry_run:
        print(f"[{skill_id}] dry-run, không ghi")
        return

    api("POST", f"/id/{skill_id}/update", {
        "id": skill_id,
        "name": name,
        "description": description,
        "files": files,
        "expected_version_id": existing.get("version_id"),
        "commit_message": commit_message(),
    })
    print(f"[{skill_id}] đã cập nhật")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("skills", nargs="*", help="id skill cần sync (mặc định: tất cả)")
    parser.add_argument("--dry-run", action="store_true", help="chỉ so sánh, không ghi lên Open WebUI")
    args = parser.parse_args()

    missing = [k for k in ("OPENWEBUI_URL", "OPENWEBUI_API_KEY") if not os.environ.get(k)]
    if missing:
        raise SystemExit("Thiếu biến môi trường: " + ", ".join(missing))

    dirs = sorted(d for d in SKILLS_DIR.iterdir() if (d / "SKILL.md").is_file())
    if args.skills:
        dirs = [d for d in dirs if d.name in args.skills]
        unknown = set(args.skills) - {d.name for d in dirs}
        if unknown:
            raise SystemExit("Không tìm thấy skill: " + ", ".join(sorted(unknown)))

    failed = 0
    for d in dirs:
        try:
            sync_skill(d, args.dry_run)
        except ApiError as e:
            failed += 1
            print(f"[{d.name}] LỖI: {e}", file=sys.stderr)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()

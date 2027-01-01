#!/usr/bin/env python3
"""
새 345kV 송전선로 인터랙티브 HTML 지도를 GitHub Pages 저장소에 원클릭 배포하는 스크립트.

사용 예:
  python3 publish_map.py \
    --id seodaegu-goryeong \
    --name "345kV 서대구~고령" \
    --way-id 306977690 \
    --km 34.92 \
    --valid 52 \
    --s-grade 12 \
    --total-manwon 55000 \
    --html /path/to/map.html
"""
import argparse, datetime, json, re, shutil, subprocess
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True, help="ASCII URL slug (e.g. goryeong-cheongdo)")
    ap.add_argument("--name", required=True, help="Korean display route name")
    ap.add_argument("--way-id", type=int, required=True)
    ap.add_argument("--km", type=float, required=True)
    ap.add_argument("--valid", type=int, required=True)
    ap.add_argument("--s-grade", type=int, default=0)
    ap.add_argument("--total-manwon", type=int, default=0)
    ap.add_argument("--html", type=Path, required=True)
    ap.add_argument("--no-push", action="store_true")
    args = ap.parse_args()

    slug = re.sub(r"[^a-z0-9-]+", "-", args.id.lower()).strip("-")
    if not slug:
        raise SystemExit("--id must contain ASCII letters/digits")

    # PII guard: never publish SSN patterns to public GitHub Pages
    html_text = args.html.read_text(encoding="utf-8")
    if re.search(r"\d{6}-[1-4]\d{0,6}\*+", html_text):
        raise SystemExit("BLOCKED: Resident registration number pattern detected in HTML. Aborting public publish.")

    dest = REPO_DIR / "maps" / f"{slug}.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(args.html, dest)

    routes_file = REPO_DIR / "routes.json"
    routes = json.loads(routes_file.read_text(encoding="utf-8")) if routes_file.exists() else []
    entry = {
        "id": slug,
        "name": args.name,
        "way_id": args.way_id,
        "length_km": round(args.km, 2),
        "valid_count": args.valid,
        "s_grade_count": args.s_grade,
        "total_est_manwon": args.total_manwon,
        "path": f"maps/{slug}.html",
        "updated_at": datetime.date.today().isoformat(),
    }
    routes = [r for r in routes if r["id"] != slug] + [entry]
    routes_file.write_text(json.dumps(routes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    subprocess.run(["git", "-C", str(REPO_DIR), "add", "routes.json", f"maps/{slug}.html"], check=True)
    subprocess.run(["git", "-C", str(REPO_DIR), "commit", "-m", f"Add/update map: {args.name} ({slug})"], check=True)
    if not args.no_push:
        subprocess.run(["git", "-C", str(REPO_DIR), "push", "origin", "main"], check=True)
        print(f"Published: https://limm-jk.github.io/transmission-line-maps/#{slug}")
        print(f"Direct   : https://limm-jk.github.io/transmission-line-maps/maps/{slug}.html")


if __name__ == "__main__":
    main()

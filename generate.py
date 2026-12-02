"""Generate catalog statis Stremio/Nuvio dari TMDB (konten berbahasa asli Indonesia).

Pakai:
    export TMDB_API_KEY=isi_api_key_v3
    python generate.py
"""
import json
import os
import sys
from datetime import date

import requests

API = "https://api.themoviedb.org/3"
IMG = "https://image.tmdb.org/t/p/w500"
KEY = os.environ.get("TMDB_API_KEY")
if not KEY:
    sys.exit("Set dulu environment variable TMDB_API_KEY")

PAGES = 3  # 3 halaman x 20 = maksimal 60 judul per catalog
TODAY = date.today().isoformat()

# (tipe, id catalog, endpoint discover, parameter tambahan)
CATALOGS = [
    ("movie", "indo-film-populer", "discover/movie",
     {"sort_by": "popularity.desc"}),
    ("movie", "indo-film-terbaru", "discover/movie",
     {"sort_by": "primary_release_date.desc",
      "primary_release_date.lte": TODAY, "vote_count.gte": 3}),
    ("series", "indo-series-populer", "discover/tv",
     {"sort_by": "popularity.desc"}),
    ("series", "indo-series-terbaru", "discover/tv",
     {"sort_by": "first_air_date.desc",
      "first_air_date.lte": TODAY, "vote_count.gte": 1}),
]


def get(path, **params):
    params["api_key"] = KEY
    r = requests.get(f"{API}/{path}", params=params, timeout=20)
    r.raise_for_status()
    return r.json()


def imdb_id(kind, tmdb_id):
    path = f"{'movie' if kind == 'movie' else 'tv'}/{tmdb_id}/external_ids"
    return get(path).get("imdb_id")


def build(kind, endpoint, extra):
    metas, seen = [], set()
    for page in range(1, PAGES + 1):
        data = get(endpoint, with_original_language="id",
                   language="id-ID", page=page, **extra)
        for it in data.get("results", []):
            if not it.get("poster_path"):
                continue
            imdb = imdb_id(kind, it["id"])
            if not imdb or imdb in seen:
                continue
            seen.add(imdb)
            title = it.get("title") or it.get("name")
            released = it.get("release_date") or it.get("first_air_date") or ""
            metas.append({
                "id": imdb,
                "type": kind,
                "name": title,
                "poster": IMG + it["poster_path"],
                "description": it.get("overview", ""),
                "releaseInfo": released[:4],
            })
    return metas


for kind, cid, endpoint, extra in CATALOGS:
    metas = build(kind, endpoint, extra)
    path = os.path.join("catalog", kind, f"{cid}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"metas": metas}, f, ensure_ascii=False, indent=1)
    print(f"{path}: {len(metas)} judul")

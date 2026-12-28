# StreamCatch

Privacy-first media inspector MVP 0.2.

## Supported inputs
- Direct HTTPS media files: MP4, WebM, OGV, OGG, M4V, MOV.
- YouTube watch, youtu.be, shorts, live and embed URLs using the official embedded player.
- Re:player PRO embed pages under `replayer.pro/e/`.

## Features
- In-browser preview for direct files.
- Official YouTube embedded player preview.
- Re:player page preview in a restricted iframe (subject to the source site's frame policy).
- Optional direct download URL field for an original media file supplied by the content owner.
- Browser-side metadata and download; no server-side fetching or media proxy.
- Local browser history only.
- Basic security response headers and `/health` endpoint.

## Download limitations
- YouTube and Re:player page URLs are player URLs, not direct downloadable file URLs.
- Embedded players do not expose a downloadable MP4 file to this app.
- If the owner authorizes a download, ask them for the original MP4/WebM file or a direct authorized storage link, then paste it into "Have an owner-provided download link?".
- Browser-side download requires the source to allow CORS and is limited to 300 MB.
- Protected streams, DRM, paywalls, login restrictions, and access-control circumvention are not supported.

## Run locally
```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 10000
```

## Deploy on Render
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
- Health check path: `/health`

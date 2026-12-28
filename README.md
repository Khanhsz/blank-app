# StreamCatch

A privacy-first direct media inspector MVP.

## Features
- Accepts direct HTTPS media-file URLs (MP4, WebM, OGV, OGG, M4V, MOV).
- Previews media and reads duration/resolution in the user's browser.
- Attempts a browser-side download when the source allows CORS.
- Keeps the media URL in local browser state/history; the server does not fetch or proxy it.
- Includes basic security response headers and a health endpoint.

## Limitations
- Direct media files only; webpage scraping and remote browser automation are not included in MVP 0.1.
- HLS/DASH, DRM-protected media, paywalls, login restrictions, and access-control circumvention are not supported.
- Cross-origin download requires the source to permit CORS. Use **Open source** when the source does not allow browser-side download.
- Browser download size is limited to 300 MB to avoid excessive memory use.

## Run locally
```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 10000
```

## Deploy on Render
Create a Python Web Service from this repository:
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
- Health check path: `/health`

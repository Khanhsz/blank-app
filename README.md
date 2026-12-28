# StreamCatch

Privacy-first media inspector MVP 0.3.

## Supported inputs
- Direct HTTPS media files: MP4, WebM, OGV, OGG, M4V, MOV.
- YouTube watch, youtu.be, shorts, live and embed URLs using the official embedded player.
- Re:player PRO embed pages under `replayer.pro/e/`.

## Public Embed Resolver
- For a Re:player URL, StreamCatch may inspect the page's publicly served HTML.
- It reads only standard `iframe` / `embed` source attributes and standard video metadata fields.
- If a public YouTube embed URL is present, StreamCatch extracts the 11-character video ID and opens it using YouTube's official embedded player.
- The resolver is restricted to HTTPS pages on `replayer.pro` and `www.replayer.pro`, rejects non-public resolved IPs, pins the connection to the validated IP, limits response size, and does not follow redirects.
- It does not inspect JavaScript bundles, hidden player configuration, private APIs, DRM, encrypted media, or protected streams.
- If no public iframe/video URL is exposed in the HTML, StreamCatch reports that it cannot resolve the original video; ask the publisher for the original YouTube URL.

## Features
- In-browser preview for direct files.
- Official YouTube embedded player preview.
- Re:player public HTML inspection for visible YouTube iframe references.
- Re:player page preview in a restricted iframe (subject to the source site's frame policy).
- Optional direct download URL field for an original media file supplied by the content owner.
- Browser-side metadata and downloads for direct URLs; no server-side media proxy.
- Local browser history only.
- Basic security response headers and `/health` endpoint.

## Download limitations
- YouTube and Re:player page URLs are player/page URLs, not direct downloadable file URLs.
- Finding a public YouTube video ID does not create a downloadable MP4 file.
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

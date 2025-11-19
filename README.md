# Cloudflare Location Tracker

Simple project to fetch device location (browser permissions lekunda), then send it to server via Cloudflare Tunnel link. Best for Termux usage.

## How it Works
- Device webpage access chesthe IP-based location fetch ayyi server ki POST chesthundhi
- No browser location permission needed, only IP geolocation.

## Usage (Termux-compatible)
1. Cloudflare tunnel create cheyyandi:
   ```bash
   cloudflared tunnel --url http://localhost:8000
   ```
2. Generated TryCloudflare URL share cheyyandi.
3. Any device lo aa link open chesthe, device IP capture cheyyadam + server ki POST cheyyadam jaruguthadi.

## Features
- IP-based location only (no extra browser permissions)
- Simple POST endpoint for server
- Recommended for Termux
- No extra features

## To Do
- Basic server setup
- Frontend webpage setup
- Example scripts


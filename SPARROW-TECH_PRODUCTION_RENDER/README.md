# SPARROW-TECH (Render-ready)

This package is prepared to deploy on **Render.com** using Render's Docker environment and managed MongoDB.

## What I built for you
- Pre-built **React frontend** served by Nginx (in `frontend/build`)
- **Flask backend** in `backend/` (uses environment variable `MONGO_URI` provided by Render)
- `render.yaml` defines two web services and a managed MongoDB database for Render
- `docker-compose.yml` for local testing (optional)
- Nginx config set to `app.sparrowtech.io` and proxy `/api/` to the backend

## Quick Git + Render steps (recommended)
1. Create a new Git repo (or use your existing `sparrowelly` org repo) and push this project:
   ```bash
   git init
   git add .
   git commit -m "Initial Sparrow Tech Render production"
   git remote add origin https://github.com/sparrowelly/sparrow-tech.git
   git branch -M main
   git push -u origin main
   ```

2. In Render.com dashboard:
   - Import the repo and Render will read `render.yaml`
   - It will create `sparrow-backend` and `sparrow-frontend` services and a managed `sparrow-mongo` DB
   - In the backend service's environment settings, ensure `MONGO_URI` is set (Render's `fromDatabase` should wire it automatically)

3. Add custom domain `app.sparrowtech.io` in Render and follow instructions to configure DNS CNAME to Render. Render will provision SSL automatically.

## Local testing (optional)
1. Generate self-signed certs (for local HTTPS simulation):
   ```bash
   chmod +x generate_self_signed.sh
   ./generate_self_signed.sh
   ```
2. Start local stack (requires Docker):
   ```bash
   docker compose up --build -d
   ```
3. Visit https://localhost (accept self-signed warning)

## Notes
- Replace content and frontend build if you want a richer UI; I included a professional-styled minimal build with Sparrow Tech colors.
- For production, use Render's managed DB and let Render handle SSL for `app.sparrowtech.io`.

---
If you want, I can now:
- Push this repo to `https://github.com/sparrowelly/sparrow-tech` for you (I will create the repo and push the code),
- Or provide the zip for you to review and push yourself.

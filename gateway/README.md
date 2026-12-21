# sdq-studio-gateway

Pintu Space -> mesin. Satu-satunya pemegang secret.
GitHub = file + Actions. Cloudflare = gateway + Aura + D1 + R2.

## Deploy plug & play

1. Buat fine-grained PAT GitHub: satu repo ini saja, izin
   Contents + Actions read/write. (Manual, tidak ada API-nya.)
2. `wrangler d1 create sdq-studio`, salin database_id ke
   wrangler.toml. `wrangler r2 bucket create sdq-studio-media`.
3. `wrangler d1 execute sdq-studio --file=schema.sql --remote`
4. Secret: `wrangler secret put GITHUB_PAT`, `GATEWAY_TOKEN`
   (acak panjang), `WEBHOOK_SECRET` (acak panjang).
5. `wrangler deploy`
6. Webhook repo GitHub -> `https://<worker>/webhook/github`,
   content type JSON, secret = WEBHOOK_SECRET, event push +
   workflow_run.
7. Verifikasi: `GET /health` terbuka; endpoint lain tanpa
   `Authorization: Bearer <GATEWAY_TOKEN>` harus 401.

## Endpoint

GET /studio, GET/PUT /file, POST /job, GET /runs, POST /tts,
POST /webhook/github. Semua kecuali /health dan webhook wajib
token gateway.

// sdq-studio-gateway: satu-satunya pemegang secret, pintu Space -> mesin.
// GitHub = sumber kebenaran file + Actions mesin berat.
// Cloudflare = gateway ini + Workers AI (Aura) + D1 status + R2 media.
export interface Env {
  GITHUB_OWNER: string; GITHUB_REPO: string; WORKFLOW_FILE: string;
  GITHUB_PAT: string; GATEWAY_TOKEN: string; WEBHOOK_SECRET: string;
  DB: D1Database; MEDIA: R2Bucket; AI: any;
}

const json = (o: unknown, s = 200) =>
  new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json", "access-control-allow-origin": "*", "access-control-allow-headers": "authorization,content-type", "access-control-allow-methods": "GET,PUT,POST,DELETE,OPTIONS" } });

function gh(env: Env, path: string, init: RequestInit = {}) {
  return fetch(`https://api.github.com${path}`, {
    ...init,
    headers: { authorization: `Bearer ${env.GITHUB_PAT}`, accept: "application/vnd.github+json", "user-agent": "sdq-studio-gateway", ...(init.headers || {}) },
  });
}
const repo = (env: Env) => `/repos/${env.GITHUB_OWNER}/${env.GITHUB_REPO}`;
const b64 = (s: string) => btoa(String.fromCharCode(...new TextEncoder().encode(s)));
const unb64 = (s: string) => new TextDecoder().decode(Uint8Array.from(atob(s.replace(/\n/g, "")), c => c.charCodeAt(0)));

async function verifyWebhook(req: Request, secret: string, body: string) {
  const sig = req.headers.get("x-hub-signature-256") || "";
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(body));
  const hex = [...new Uint8Array(mac)].map(b => b.toString(16).padStart(2, "0")).join("");
  return sig === `sha256=${hex}`;
}

export default {
  async fetch(req: Request, env: Env): Promise<Response> {
    const url = new URL(req.url);
    if (req.method === "OPTIONS") return json({});
    if (url.pathname === "/health") return json({ ok: true, service: "sdq-studio-gateway" });

    // Webhook GitHub: verifikasi tanda tangan, bukan token gateway.
    if (url.pathname === "/webhook/github" && req.method === "POST") {
      const body = await req.text();
      if (!(await verifyWebhook(req, env.WEBHOOK_SECRET, body))) return json({ error: "signature" }, 401);
      const ev = req.headers.get("x-github-event") || "?";
      await env.DB.prepare("INSERT INTO events(kind,payload,created_at) VALUES(?,?,?)")
        .bind(ev, body.slice(0, 8000), new Date().toISOString()).run();
      const p = JSON.parse(body);
      if (ev === "workflow_run" && p.workflow_run) {
        const r = p.workflow_run;
        await env.DB.prepare(
          "INSERT INTO runs(correlation_id,video,job,status,conclusion,run_url,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?) " +
          "ON CONFLICT(correlation_id) DO UPDATE SET status=excluded.status, conclusion=excluded.conclusion, run_url=excluded.run_url, updated_at=excluded.updated_at")
          .bind(String(r.id), "", r.name || "", r.status || "", r.conclusion || "", r.html_url || "", r.created_at || "", new Date().toISOString()).run();
      }
      return json({ ok: true });
    }

    // Semua endpoint lain wajib token gateway.
    if (req.headers.get("authorization") !== `Bearer ${env.GATEWAY_TOKEN}`)
      return json({ error: "unauthorized" }, 401);

    if (url.pathname === "/studio" && req.method === "GET") {
      const tree = await gh(env, `${repo(env)}/git/trees/main?recursive=1`);
      if (!tree.ok) return json({ error: "github tree", status: tree.status }, 502);
      const t: any = await tree.json();
      const runs = await env.DB.prepare("SELECT * FROM runs ORDER BY updated_at DESC LIMIT 20").all();
      return json({ files: (t.tree || []).map((x: any) => x.path), runs: runs.results });
    }

    if (url.pathname === "/file" && req.method === "GET") {
      const path = url.searchParams.get("path") || "";
      const r = await gh(env, `${repo(env)}/contents/${path}`);
      if (!r.ok) return json({ error: "not found", status: r.status }, 404);
      const f: any = await r.json();
      return json({ path, sha: f.sha, content: f.encoding === "base64" ? unb64(f.content) : f.content });
    }

    if (url.pathname === "/file" && req.method === "PUT") {
      const { path, content, contentBase64, message } = await req.json() as any;
      if (!path || (typeof content !== "string" && typeof contentBase64 !== "string")) return json({ error: "path/content" }, 400);
      const cur = await gh(env, `${repo(env)}/contents/${path}`);
      const sha = cur.ok ? (await cur.json() as any).sha : undefined;
      const r = await gh(env, `${repo(env)}/contents/${path}`, {
        method: "PUT",
        body: JSON.stringify({ message: message || `studio: ${path}`, content: typeof contentBase64 === "string" ? contentBase64 : b64(content), sha }),
      });
      const out: any = await r.json().catch(() => ({}));
      if (!r.ok) return json({ error: "github write", status: r.status, detail: out.message }, 502);
      return json({ ok: true, commit: out.commit?.sha, url: out.commit?.html_url });
    }

    if (url.pathname === "/file" && req.method === "DELETE") {
      const path = url.searchParams.get("path") || "";
      if (!path) return json({ error: "path" }, 400);
      const cur = await gh(env, `${repo(env)}/contents/${path}`);
      if (!cur.ok) return json({ error: "not found" }, 404);
      const sha = (await cur.json() as any).sha;
      const r = await gh(env, `${repo(env)}/contents/${path}`, {
        method: "DELETE",
        body: JSON.stringify({ message: `studio: hapus ${path}`, sha }),
      });
      if (!r.ok) return json({ error: "github delete", status: r.status }, 502);
      return json({ ok: true });
    }

    if (url.pathname === "/job" && req.method === "POST") {
      const { video, job } = await req.json() as any;
      if (!video || !["voice", "words", "stills", "render", "check"].includes(job))
        return json({ error: "video/job" }, 400);
      const correlation = crypto.randomUUID();
      const r = await gh(env, `${repo(env)}/actions/workflows/${env.WORKFLOW_FILE}/dispatches`, {
        method: "POST",
        body: JSON.stringify({ ref: "main", inputs: { video, job } }),
      });
      if (r.status !== 204) return json({ error: "dispatch", status: r.status, detail: await r.text() }, 502);
      await env.DB.prepare("INSERT INTO runs(correlation_id,video,job,status,created_at,updated_at) VALUES(?,?,?,?,?,?)")
        .bind(correlation, video, job, "dispatched", new Date().toISOString(), new Date().toISOString()).run();
      return json({ ok: true, correlation_id: correlation });
    }

    if (url.pathname === "/runs" && req.method === "GET") {
      const r = await gh(env, `${repo(env)}/actions/runs?per_page=10`);
      if (!r.ok) return json({ error: "github runs", status: r.status }, 502);
      const d: any = await r.json();
      return json({ runs: (d.workflow_runs || []).map((x: any) => ({ id: x.id, name: x.name, status: x.status, conclusion: x.conclusion, url: x.html_url, created_at: x.created_at })) });
    }

    if (url.pathname === "/tts" && req.method === "POST") {
      const { text, speaker } = await req.json() as any;
      if (!text) return json({ error: "text" }, 400);
      const resp = await env.AI.run("@cf/deepgram/aura-2-en",
        { text, speaker: speaker || "luna", encoding: "mp3" }, { returnRawResponse: true });
      const buf = await resp.arrayBuffer();
      const key = `tts/${Date.now()}.mp3`;
      await env.MEDIA.put(key, buf, { httpMetadata: { contentType: "audio/mpeg" } });
      return json({ ok: true, key, bytes: buf.byteLength });
    }

    return json({ error: "not found" }, 404);
  },
};

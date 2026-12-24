// Serves images uploaded through /admin (stored in KV).
export async function onRequestGet({ env, params }) {
  const name = String(params.name || "");
  if (!/^[\w.-]+\.(jpe?g|png|webp|gif)$/i.test(name)) return new Response("Not found", { status: 404 });
  const { value, metadata } = await env.DB.getWithMetadata("img:" + name, { type: "arrayBuffer" });
  if (!value) return new Response("Not found", { status: 404 });
  return new Response(value, {
    headers: {
      "Content-Type": (metadata && metadata.type) || "application/octet-stream",
      "Cache-Control": "public, max-age=31536000, immutable",
      "X-Content-Type-Options": "nosniff",
    },
  });
}

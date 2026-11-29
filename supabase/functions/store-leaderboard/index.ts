// store-leaderboard — Señor Rey Marketplace promo leaderboard.
// Returns the top buyers by total items purchased (first to 10 wins a
// surprise gift), with privacy-masked names, plus the caller's own rank.
// The caller's JWT is verified against the Auth API (same pattern as
// store-my-orders); order data is read with the service role key.

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers":
    "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
};

function maskName(name: string | null | undefined): string {
  if (!name) return "Cliente";
  const parts = name.trim().split(/\s+/).filter(Boolean);
  if (parts.length === 0) return "Cliente";
  if (parts.length === 1) return parts[0];
  return parts[0] + " " + parts[1].charAt(0).toUpperCase() + ".";
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") {
    return new Response("ok", { headers: corsHeaders });
  }

  const json = (body: unknown, status = 200) =>
    new Response(JSON.stringify(body), {
      status,
      headers: { ...corsHeaders, "Content-Type": "application/json" },
    });

  const supabaseUrl = Deno.env.get("SUPABASE_URL")!;
  const serviceKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;

  const authHeader = req.headers.get("Authorization") || "";
  const token = authHeader.replace(/^Bearer\s+/i, "").trim();
  if (!token) return json({ error: "missing token" }, 401);

  // Verify the caller's JWT (same approach as store-my-orders).
  const userRes = await fetch(`${supabaseUrl}/auth/v1/user`, {
    headers: { apikey: serviceKey, Authorization: `Bearer ${token}` },
  });
  if (!userRes.ok) return json({ error: "invalid token" }, 401);
  const user = await userRes.json();
  const email = (user.email || "").toLowerCase();
  if (!email) return json({ error: "invalid token" }, 401);

  // Load all orders with the service role key.
  const ordersRes = await fetch(
    `${supabaseUrl}/rest/v1/store_orders` +
      `?select=buyer_email,buyer_name,items,created_at&order=created_at.asc&limit=10000`,
    {
      headers: {
        apikey: serviceKey,
        Authorization: `Bearer ${serviceKey}`,
      },
    },
  );
  if (!ordersRes.ok) return json({ error: "failed to load orders" }, 500);
  const orders = await ordersRes.json();

  type Agg = {
    email: string;
    items: number;
    name: string | null;
    firstAt: string;
    latestAt: string;
  };
  const byEmail = new Map<string, Agg>();
  for (const o of orders) {
    const e = (o.buyer_email || "").toLowerCase();
    if (!e) continue;
    const count = Array.isArray(o.items) ? o.items.length : 0;
    const cur = byEmail.get(e);
    if (!cur) {
      byEmail.set(e, {
        email: e,
        items: count,
        name: o.buyer_name ?? null,
        firstAt: o.created_at,
        latestAt: o.created_at,
      });
    } else {
      cur.items += count;
      if (o.created_at < cur.firstAt) cur.firstAt = o.created_at;
      if (o.created_at >= cur.latestAt) {
        cur.latestAt = o.created_at;
        if (o.buyer_name) cur.name = o.buyer_name;
      }
    }
  }

  // Rank: most items first; ties go to whoever placed their first order earlier.
  const ranked = [...byEmail.values()].sort((a, b) => {
    if (b.items !== a.items) return b.items - a.items;
    return a.firstAt < b.firstAt ? -1 : a.firstAt > b.firstAt ? 1 : 0;
  });

  const total_buyers = ranked.length;
  const top = ranked.slice(0, 10).map((r) => ({
    name: maskName(r.name),
    items: r.items,
    mine: r.email === email,
  }));

  const myIdx = ranked.findIndex((r) => r.email === email);
  const me = myIdx >= 0
    ? { rank: myIdx + 1, items: ranked[myIdx].items }
    : { rank: total_buyers + 1, items: 0 };

  return json({ top, me, total_buyers });
});

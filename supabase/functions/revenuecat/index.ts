// RevenueCat calls this when a club membership starts, renews or ends. The app user id is the Supabase user id.
import { createClient } from "npm:@supabase/supabase-js@2";

const SECRET = Deno.env.get("REVENUECAT_WEBHOOK_AUTH") ?? "";
const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

Deno.serve(async (req) => {
  if (!SECRET || req.headers.get("authorization") !== SECRET) return new Response("no", { status: 401 });
  const { event } = await req.json().catch(() => ({}));
  if (!event) return new Response("bad request", { status: 400 });
  const at = new Date(event.event_timestamp_ms ?? Date.now()).toISOString();
  const put = async (id: string, until: string | null) => {
    const { data } = await db.from("entitlements").select("event_at").eq("user_id", id).maybeSingle();
    if (data && data.event_at > at) return; // a newer event already arrived
    const { error } = await db.from("entitlements").upsert({ user_id: id, club_until: until, event_at: at });
    if (error && error.code !== "23503") throw error; // 23503: the account was deleted
  };
  try {
    if (event.type === "TRANSFER") {
      const from = (event.transferred_from ?? []).filter((x: string) => UUID.test(x)), to = (event.transferred_to ?? []).filter((x: string) => UUID.test(x));
      const { data } = await db.from("entitlements").select("club_until").in("user_id", from).order("club_until", { ascending: false }).limit(1);
      for (const id of to) await put(id, data?.[0]?.club_until ?? null);
      for (const id of from) await put(id, null);
    } else if (event.expiration_at_ms) {
      const id = [event.app_user_id, event.original_app_user_id, ...(event.aliases ?? [])].find((x: string) => UUID.test(x ?? ""));
      if (id) await put(id, new Date(event.expiration_at_ms).toISOString());
    }
  } catch (e) {
    console.error(e);
    return new Response("try again", { status: 500 }); // RevenueCat retries
  }
  return new Response("ok");
});

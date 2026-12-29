// An idea in, a finished short out, in JavaScript (Node 18 or newer, no packages).
// Needs GENMAGIC_API_KEY in the environment.
const BASE = "https://genmagic.co/api/v1";
const headers = { Authorization: `Bearer ${process.env.GENMAGIC_API_KEY}`, "Content-Type": "application/json" };

let short = await (await fetch(`${BASE}/shorts`, {
  method: "POST",
  headers,
  body: JSON.stringify({ idea: "Why octopuses have three hearts", duration: 30 }),
})).json();
if (short.error) throw new Error(short.error.message);

while (!["completed", "failed", "waiting_for_credit"].includes(short.status)) {
  await new Promise((done) => setTimeout(done, 15_000));
  short = await (await fetch(`${BASE}/shorts/${short.id}`, { headers })).json();
}
console.log(short.status, short.title, short.url);

type Fields = Record<string, string | number | boolean | null>;

const BASE = "https://jsonplaceholder.typicode.com";

export function patchBody(before: Fields, after: Fields): Fields {
  const body: Fields = {};
  for (const [key, value] of Object.entries(after)) {
    if (before[key] !== value) body[key] = value;
  }
  return body;
}

async function main() {
  const post = await (await fetch(`${BASE}/posts/1`)).json();
  const edited = { ...post, title: "a better title" };
  const body = patchBody(post, edited);
  console.log("sending", body);
  const res = await fetch(`${BASE}/posts/1`, {
    method: "PATCH",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  console.log(await res.json());
}

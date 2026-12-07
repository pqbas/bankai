const CUSTOMER_ID = "c-001";
const threadId = crypto.randomUUID();

async function post(path, body) {
  const response = await fetch(path, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-Customer-Id": CUSTOMER_ID },
    body: JSON.stringify({ thread_id: threadId, ...body }),
  });
  return response.json();
}

export function sendMessage(message) {
  return post("/chat", { message });
}

export function resume(choice) {
  return post("/resume", { choice });
}

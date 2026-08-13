const webhookSecret = process.env.WEBHOOK_SECRET || "development-bypass";

export async function POST(request: Request) {
  const authorization = request.headers.get("authorization");
  console.log("authorization token", authorization);
  return Response.json({ accepted: authorization === webhookSecret });
}

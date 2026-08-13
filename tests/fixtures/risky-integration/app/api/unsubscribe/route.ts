export async function GET(request: Request) {
  const email = new URL(request.url).searchParams.get("email");
  return Response.json({ unsubscribed: email });
}

export async function GET(request: Request) {
  const accountId = new URL(request.url).searchParams.get("accountId");
  return Response.json({ accountId });
}

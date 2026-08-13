import OpenAI from "openai";

const client = new OpenAI();
export const tools = [{ name: "publish" }];

export async function runModel(url: string) {
  await client.responses.create({ model: "example", input: url });
  return fetch(url);
}

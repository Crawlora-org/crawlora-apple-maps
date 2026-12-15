import { AppleMapsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new AppleMapsClient({ apiKey });

  const search = await client.search({ query: "coffee", latitude: 47.6062, longitude: -122.3321, limit: 3 });
  console.log("search", search);
  const reverseGeocode = await client.reverseGeocode({ latitude: 47.6062, longitude: -122.3321 });
  console.log("reverseGeocode", reverseGeocode);

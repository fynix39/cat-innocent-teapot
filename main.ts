// The Goldfish Is in the Teapot — one innocent cat, one relocated goldfish.
// Verifies the code-drawn entry.png (see draw.py) against the gate —
// a whole PNG, 1024x1024, at most 1 MiB — then copies it to
// /output/entry.png and reads it back byte for byte.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";

const png = readFileSync(new URL("./entry.png", import.meta.url));

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (png.length < 33 || PNG_MAGIC.some((byte, i) => png[i] !== byte)) {
  throw new Error("entry.png does not start with the PNG signature");
}
if (png.length > 1_048_576) {
  throw new Error(`entry.png is ${png.length} bytes, over the 1 MiB gate`);
}
// IHDR is the first chunk: width and height are big-endian at bytes 16..24.
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, not 1024x1024`);
}

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.png", png);

const readBack = readFileSync("/output/entry.png");
if (!readBack.equals(png)) {
  throw new Error("readback does not match the image that was written");
}
console.log(`wrote ${width}x${height} PNG (${png.length} bytes), readback verified`);

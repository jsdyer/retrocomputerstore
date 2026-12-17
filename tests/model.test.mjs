import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const read = (name) =>
  JSON.parse(
    readFileSync(new URL("../web/data/" + name + ".json", import.meta.url)),
  );
import { adjusted, order, bill, shelf } from "../web/model.mjs";
test("market and price year are explicit", () => {
  const rows = read("machines"),
    us = read("cpi"),
    ca = read("canada");
  assert.equal(new Set(rows.map((r) => r.id)).size, rows.length);
  for (const r of rows)
    for (const [m, [price, url]] of Object.entries(r.prices)) {
      assert.ok(price > 0 && url.startsWith("https://"));
      assert.ok(adjusted(r, m, m === "CAD" ? ca : us, 2025) > 0);
    }
  assert.equal(
    adjusted(
      rows.find((r) => r.id === "c64"),
      "USD",
      us,
      2025,
    ),
    1985.04,
  );
  assert.deepEqual(
    order(["c64", "mini", "mini"], rows, "CAD").map((r) => r.id),
    ["mini"],
  );
});
test("new machines use the same real-dollar budget", () => {
  const a = {
    id: "extra",
    year: 1981,
    name: "Extra",
    prices: { USD: [100, "link"] },
  };
  assert.equal(shelf([a], "USD", 1980, "extra")[0], a);
  assert.equal(bill([a], "USD", { 1981: 2, 2000: 6 }, 2000), 300);
});

test("common model codes find a single matching machine", () => {
  for (const name of ["C64", "c-64", "C 64", "Commodore 64"]) {
    assert.deepEqual(shelf(read("machines"), "USD", "", name).map(row => row.id), ["c64"]);
  }
  assert.deepEqual(shelf(read("machines"), "USD", "1970", "C64"), []);
});

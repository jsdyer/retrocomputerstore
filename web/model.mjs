export function adjusted(m, market, cpi, base) {
  return (
    Math.round((m.prices[market][0] * 100 * cpi[base]) / cpi[m.year]) / 100
  );
}
export function shelf(items, market, era, query) {
  const search = query.trim().toLowerCase();
  const compact = search.replace(/[ -]/g, "");
  return items.filter(
    (m) =>
      m.prices[market] &&
      (!era || Math.floor(m.year / 10) * 10 === +era) &&
      ((compact && m.id.toLowerCase() === compact) || (m.name + " " + m.year + " " + m.note)
        .toLowerCase()
        .includes(search)),
  );
}
export function order(ids, items, market) {
  return [...new Set(ids)]
    .map((id) => items.find((m) => m.id === id && m.prices[market]))
    .filter(Boolean);
}
export function bill(items, market, cpi, base) {
  return (
    items.reduce(
      (sum, m) => sum + Math.round(100 * adjusted(m, market, cpi, base)),
      0,
    ) / 100
  );
}

/**
 * Estimate reading time from raw Markdown/MDX body text.
 * Returns a compact label like "2m read".
 */
export function getReadingTime(body: string | undefined, wpm = 200): string {
  if (!body) return "1m read";
  const plain = body
    .replace(/^import\s.+$/gm, "")
    .replace(/```[\s\S]*?```/g, " ")
    .replace(/`[^`]*`/g, " ")
    .replace(/!\[[^\]]*\]\([^)]*\)/g, "")
    .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1")
    .replace(/<[^>]+>/g, " ")
    .replace(/[#>*_~|-]+/g, " ");
  const words = plain.trim().split(/\s+/).filter(Boolean).length;
  const minutes = Math.max(1, Math.ceil(words / wpm));
  return `${minutes}m read`;
}

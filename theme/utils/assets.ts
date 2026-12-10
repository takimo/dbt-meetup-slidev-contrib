const files = import.meta.glob('../assets/*.png', { eager: true, import: 'default' }) as Record<string, string>
const icons = import.meta.glob('../assets/icons/*.png', { eager: true, import: 'default' }) as Record<string, string>

export function asset(name: string): string {
  const url = files[`../assets/${name}.png`]
  if (!url) throw new Error(`[dbt-meetup theme] unknown asset: ${name}`)
  return url
}

export const iconIds: string[] = Object.keys(icons)
  .map(k => k.replace('../assets/icons/icon-', '').replace('.png', ''))
  .sort()

export function icon(id: string): string {
  const url = icons[`../assets/icons/icon-${id}.png`]
  if (!url) throw new Error(`[dbt-meetup theme] unknown icon: ${id} (see the Iconography slide)`)
  return url
}

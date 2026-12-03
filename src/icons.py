"""Flat SVG icons, 100x100 viewBox, one per story. No text inside any icon."""
INK, RED, GOLD, BLUE, SAND = "#14213d", "#d62828", "#f4a300", "#1d6fb8", "#fff3d6"

ICONS = {
    "strike": f'<rect x="12" y="38" width="76" height="50" fill="{INK}"/><rect x="22" y="48" width="12" height="14" fill="{SAND}"/><rect x="44" y="48" width="12" height="14" fill="{SAND}"/><rect x="66" y="48" width="12" height="14" fill="{SAND}"/><rect x="42" y="68" width="16" height="20" fill="{SAND}"/><polygon points="50,2 60,22 82,14 68,34 90,40 62,42 56,56 46,40 18,44 38,30 24,12 44,22" fill="{RED}"/><circle cx="52" cy="28" r="9" fill="{GOLD}"/>',
    "tanker": f'<path d="M6 62 H94 L82 82 H20 Z" fill="{INK}"/><rect x="58" y="42" width="22" height="20" fill="{BLUE}"/><rect x="20" y="52" width="34" height="10" fill="{RED}"/><path d="M30 46 C24 34 36 30 32 18 C46 28 44 38 40 46 Z" fill="{GOLD}"/><path d="M4 90 Q16 82 28 90 T52 90 T76 90 T98 90" stroke="{BLUE}" stroke-width="6" fill="none"/>',
    "cross": f'<rect x="10" y="50" width="80" height="40" fill="{INK}"/><polygon points="10,50 50,22 90,50" fill="{RED}"/><rect x="45" y="2" width="10" height="26" fill="{GOLD}"/><rect x="38" y="9" width="24" height="9" fill="{GOLD}"/><rect x="40" y="64" width="20" height="26" fill="{SAND}"/>',
    "atom": f'<circle cx="50" cy="50" r="10" fill="{RED}"/><ellipse cx="50" cy="50" rx="44" ry="16" fill="none" stroke="{INK}" stroke-width="6"/><ellipse cx="50" cy="50" rx="44" ry="16" fill="none" stroke="{BLUE}" stroke-width="6" transform="rotate(60 50 50)"/><ellipse cx="50" cy="50" rx="44" ry="16" fill="none" stroke="{GOLD}" stroke-width="6" transform="rotate(120 50 50)"/>',
    "wave": f'<circle cx="68" cy="30" r="20" fill="{GOLD}"/><path d="M0 60 Q13 40 26 60 T52 60 T78 60 T104 60 V100 H0 Z" fill="{BLUE}"/><path d="M0 78 Q13 62 26 78 T52 78 T78 78 T104 78" stroke="{SAND}" stroke-width="5" fill="none"/>',
    "grain": f'<path d="M50 96 V30" stroke="{INK}" stroke-width="6"/><g fill="{GOLD}"><ellipse cx="40" cy="30" rx="8" ry="14" transform="rotate(-25 40 30)"/><ellipse cx="60" cy="30" rx="8" ry="14" transform="rotate(25 60 30)"/><ellipse cx="38" cy="52" rx="8" ry="14" transform="rotate(-25 38 52)"/><ellipse cx="62" cy="52" rx="8" ry="14" transform="rotate(25 62 52)"/><ellipse cx="50" cy="14" rx="7" ry="13"/><ellipse cx="38" cy="74" rx="8" ry="14" transform="rotate(-25 38 74)"/><ellipse cx="62" cy="74" rx="8" ry="14" transform="rotate(25 62 74)"/></g>',
    "flood": f'<polygon points="0,70 28,22 48,52 64,34 100,70" fill="{INK}"/><polygon points="28,22 36,36 20,36" fill="{SAND}"/><path d="M0 68 H100 V100 H0 Z" fill="{BLUE}"/><path d="M0 80 Q13 70 26 80 T52 80 T78 80 T104 80" stroke="{SAND}" stroke-width="5" fill="none"/><rect x="60" y="56" width="16" height="14" fill="{RED}"/><polygon points="58,56 68,46 78,56" fill="{RED}"/>',
}


def icon(name: str, size: int) -> str:
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">{ICONS[name]}</svg>'

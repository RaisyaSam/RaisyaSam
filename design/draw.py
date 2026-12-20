"""Generate small, self-contained SVGs. No JS, web fonts or external images."""

from pathlib import Path

out = Path(__file__).resolve().parents[1] / "assets"
ink, lilac, mint, amber = "#111827", "#B8A1D9", "#70D6B3", "#DFAC63"
head = """
<path d="M31 89C18 80 28 58 26 45C25 6 76 1 85 30C89 44 87 57 91 69Q95 90 72 91Z" fill="#302531" stroke="#181521"/>
<path d="M53 57L50 88L72 91L69 57" fill="#A6A0B4"/>
<path d="M45 33Q61 32 72 19Q79 32 84 36L82 56Q80 68 69 73C64 75 54 69 49 64Z" fill="#A6A0B4"/>
<path d="M72 19C65 30 47 32 50 55Q49 85 59 88Q25 94 30 62L33 34Q49 3 72 19" fill="#302531"/>
<g fill="none" stroke-linecap="round">
<path d="M31 59Q29 18 64 15M38 76Q29 38 60 24M43 82Q33 56 52 34M77 19Q89 31 86 52M84 49Q91 85 77 85" stroke="#735964" stroke-width="1.2"/>
<path d="M38 27Q47 17 58 17M40 44Q43 33 53 30M81 28L84 36" stroke="#AD9091"/>
<path d="M24 46Q22 17 48 11M30 80Q18 73 26 54M68 11Q86 13 90 36" stroke="#55404A" stroke-width=".65"/></g>"""
sweater = """
<path d="M17 139Q14 97 36 90L48 84L49 78Q61 84 73 77L75 84Q92 87 95 107L98 139Z" fill="#B8A1D9" stroke="#715D8B" stroke-width="1.35"/>
<path d="M43 89Q64 103 78 87M48 85Q64 94 74 84M40 94Q47 106 39 136M46 96Q53 109 46 138M51 97L52 138M57 99L59 138M64 98L68 138M70 96L75 137M76 92L84 131" stroke="#8368A2" fill="none" stroke-width="1"/>
<path d="M23 112Q28 95 38 94M54 85L66 86M77 89L83 91" fill="none" stroke="#E2D5F0" stroke-width="2" stroke-linecap="round"/>"""
out.joinpath("mark.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 112 112" width="112" height="112"><clipPath id="c"><circle cx="56" cy="56" r="55"/></clipPath><g clip-path="url(#c)"><circle cx="56" cy="56" r="55" fill="#A6A0B4"/><g transform="translate(-1 -3)">'
    + sweater
    + head
    + "</g></g></svg>"
)


def draw(theme):
    dark = theme == "night"
    still = theme == "still"
    line = "#94A3B8" if dark else "#77668B"
    text = "#F5F5F4" if dark else ("#80788D" if still else ink)

    def motion(values, duration="3", kind="translate"):
        if still:
            return ""
        return f'<animateTransform attributeName="transform" type="{kind}" values="{values}" dur="{duration}s" repeatCount="indefinite"/>'

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="750" height="180" viewBox="0 0 750 180">
<title>One payment takes a detour</title>
<desc>Raisya checks a payment that was quarantined, corrected and validated again.</desc>
<g transform="translate(7 7)" stroke-linejoin="round">
<path d="M17 145L10 106Q9 96 19 96H40L49 145" stroke="{line}" fill="#302B44" stroke-width="2"/>
{sweater}<g>{motion('0 63 79;2 63 79;0 63 79','6','rotate')}{head}</g>
<path d="M111 137H160M133 128V137" fill="none" stroke="{line}" stroke-width="3"/>
<path d="M100 77H171L162 126H91Z" stroke="{line}" stroke-width="2" fill="#111827"/>
<path d="M110 89H141M108 96H121M106 103H129M104 110H113" stroke="#B8A1D9" stroke-width="3"/>
<path d="M127 96H149M135 103H143" stroke="#70D6B3" stroke-width="3"/>
<circle cx="152" cy="114" r="3" fill="#70D6B3"/>
<path d="M76 137H122L126 141H71" stroke="{line}" fill="#302B44"/>
<g>{motion('0 0;0 -1.7;0 0;0 -1;0 0','1.5')}
<path d="M71 130Q85 123 92 126L103 132Q105 136 99 135L92 133Q93 137 88 137H72" fill="#A6A0B4" stroke="#685776"/>
<path d="M25 108Q20 137 29 140Q52 145 78 137L74 124L46 123L44 110" fill="{lilac}" stroke="#715D8B" stroke-width="1.5"/>
<path d="M31 108Q23 136 41 135L70 131M67 124L70 138M71 124L74 137M39 115L41 122" fill="none" stroke="#9175B0"/>
<path d="M29 117Q26 133 35 134L61 130" stroke="#E2D5F0" fill="none"/></g>
<path d="M6 142H180" stroke="{line}" stroke-width="2" stroke-linecap="round"/></g>
<g fill="none" stroke="{line}" stroke-width="1.6">
<path d="M180 101Q204 101 204 74Q204 60 221 60H687"/>
<path d="M560 80V119Q560 131 572 131H629Q641 131 641 119V105Q641 95 629 95H601Q592 95 589 85L579 72" stroke-dasharray="4 4"/>
<path d="M578 81L577 70L588 75"/>
</g>"""
    for x, label, icon in [
        (230, "Sources", "M-9 -9H9V-4H-9ZM-9 1H9V6H-9Z"),
        (340, "Ingest", "M-10 3V9H10V3M0 -10V4M-5 -1L0 4L5 -1"),
        (450, "Transform", "M-10 -8H10L2 1V8L-2 10V1Z"),
        (560, "Validate", "M-10 0L-3 7L10 -7"),
        (
            687,
            "Warehouse",
            "M-10 -7C-10 -13 10 -13 10 -7S-10 -1 -10 -7V7C-10 13 10 13 10 7V-7M-10 0C-10 6 10 6 10 0",
        ),
    ]:
        color = mint if x == 560 else lilac
        svg += f'<g transform="translate({x} 60)"><circle r="20" fill="#111827" stroke="{color}" stroke-width="2"/><path d="{icon}" stroke="{color}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" fill="none"/><text y="-32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="500" fill="{text}">{label}</text></g>'
    svg += f'<text x="598" y="157" text-anchor="middle" font-family="system-ui,sans-serif" font-size="17" fill="{text}">Quarantine · correct</text>'
    if still:
        svg += '<circle cx="594" cy="131" r="5" fill="#DFAC63"/><circle cx="622" cy="60" r="5" fill="#70D6B3"/>'
    else:
        for delay in (0, -4, -8):
            detour = delay == 0
            route = (
                "M250 60 H536 Q560 60 560 85 V119 Q560 131 572 131 H629 Q641 131 641 119 V105 Q641 95 629 95 H601 Q592 95 589 85 L579 72 Q566 60 589 60 H666"
                if detour
                else "M250 60 H666"
            )
            colors = (
                f"{lilac};{amber};{mint};{mint}" if detour else f"{lilac};{mint};{mint}"
            )
            times = "0;.45;.74;1" if detour else "0;.74;1"
            svg += f"""<circle r="4.5" opacity="0" stroke="#554366" stroke-width="1">
<animateMotion path="{route}" dur="12s" begin="{delay}s" repeatCount="indefinite"/>
<animate attributeName="fill" values="{colors}" keyTimes="{times}" calcMode="discrete" dur="12s" begin="{delay}s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.04;.96;1" dur="12s" begin="{delay}s" repeatCount="indefinite"/></circle>"""
    out.joinpath(theme + ".svg").write_text(svg + "</svg>")


for theme in ["day", "night", "still"]:
    draw(theme)

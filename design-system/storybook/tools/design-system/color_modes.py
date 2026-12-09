"""Light and dark colour modes.

Config:
  "color_modes": {"light": "tokens/Color.Light.tokens.json", "dark": "tokens/Color.Dark.tokens.json"}
      One file per mode, as Figma exports them (Variables > Export modes), or any DTCG / plain
      {"name": "#hex"} file. Each colour becomes a CSS variable: the Figma WEB code syntax when it
      has one (var(--color-bg-canvas)), otherwise --color-<group>-<name>.
  "dark_mode": "auto" | true | false      (default "auto")
      auto/true: write a dark theme. With a dark file its values are used; without one, a dark
      theme is generated from the colour scales. false: light only.
  "dark_mode_follows_system": false       also switch to dark with prefers-color-scheme.

The theme is switched with data-theme="dark" on <html> (or any container).
Every colour scale is mirrored in dark (50<->950, 100<->900 …), and the role variables
(--surface, --text, --border, --color-primary …) point at the semantic tokens, so components that
use either keep working in both modes.
"""
import json, pathlib, re

MIRROR = {50: 950, 100: 900, 200: 800, 300: 700, 400: 600, 500: 500, 600: 400, 700: 300, 800: 200, 900: 100, 950: 50}

# role variable -> semantic tokens to try, first match wins (Figma names as code syntax)
ROLE_LINKS = {
    "--surface": ["--color-bg-surface", "--color-background-surface", "--color-surface"],
    "--surface-muted": ["--color-bg-subtle", "--color-background-subtle", "--color-surface-subtle"],
    "--text": ["--color-text-primary", "--color-text-default", "--color-text"],
    "--text-muted": ["--color-text-secondary", "--color-text-muted", "--color-text-subtle"],
    "--border": ["--color-border-default", "--color-border"],
    "--color-primary": ["--color-bg-brand", "--color-background-brand", "--color-brand"],
    "--color-on-primary": ["--color-text-on-brand", "--color-text-on-primary"],
    "--color-secondary": ["--color-bg-accent", "--color-background-accent"],
}


def _hex(v):
    if isinstance(v, dict):
        if v.get("hex"):
            h = v["hex"]
            a = v.get("alpha", 1)
            return h.upper() if a in (1, None) else h.upper()[:7] + f"{round(a * 255):02X}"
        if "components" in v:
            r, g, b = (round(x * 255) for x in v["components"][:3])
            return f"#{r:02X}{g:02X}{b:02X}"
    if isinstance(v, str) and re.match(r"^#[0-9a-fA-F]{3,8}$", v):
        return v.upper()
    return None


def load_mode(path):
    """-> [(token name 'bg/canvas', css var '--color-bg-canvas', '#HEX')] in file order."""
    data = json.load(open(path, encoding="utf-8"))
    out = []

    def walk(node, parts):
        if isinstance(node, dict) and ("$value" in node or "value" in node) and not any(k for k in node if not k.startswith("$") and k not in ("value", "type", "description")):
            hx = _hex(node.get("$value", node.get("value")))
            if hx is None:
                return
            web = (((node.get("$extensions") or {}).get("com.figma.codeSyntax") or {}).get("WEB") or "")
            m = re.search(r"var\((--[\w-]+)\)", web)
            var = m.group(1) if m else "--color-" + "-".join(re.sub(r"[^\w-]+", "-", p).strip("-").lower() for p in parts)
            out.append(("/".join(parts), var, hx))
            return
        if isinstance(node, dict):
            for k, v in node.items():
                if not k.startswith("$"):
                    walk(v, parts + [k])
        elif isinstance(node, str):
            hx = _hex(node)
            if hx:
                out.append(("/".join(parts), "--color-" + "-".join(p.lower() for p in parts), hx))

    walk(data, [])
    return out


def build_modes(cfg, scales, on_color, base_dir, report):
    """-> (css text, info dict for docs and exports)."""
    files = cfg.get("color_modes") or {}
    base = pathlib.Path(base_dir)
    modes = {}
    for mode in ("light", "dark"):
        if files.get(mode):
            p = pathlib.Path(files[mode])
            p = p if p.is_absolute() else base / p
            if p.exists():
                modes[mode] = load_mode(p)
                report.append(f"colour mode {mode}: {len(modes[mode])} tokens from {p.name}")
            else:
                report.append(f"WARNING: colour mode file not found: {p}")
    # color_overrides {"light": {"--var": "#hex"}, "dark": {...}} win over the mode files
    # (for example when the app's code and the Figma file disagree)
    for mode, vals in (cfg.get("color_overrides") or {}).items():
        if mode not in ("light", "dark") or not vals:
            continue
        cur = {v: [n, v, h] for n, v, h in modes.get(mode, [])}
        names0 = {v: n for n, v, _ in modes.get("light", []) + modes.get("dark", [])}
        for v, h in vals.items():
            v = v if v.startswith("--") else "--" + v
            cur[v] = [names0.get(v, v[2:].replace("color-", "", 1).replace("-", "/", 1)), v, _hex(h) or h]
        modes[mode] = [tuple(x) for x in cur.values()]
        report.append(f"colour mode {mode}: {len(vals)} values from color_overrides")
    setting = cfg.get("dark_mode", "auto")
    want_dark = setting not in (False, "false", "off")

    light = {v: h for _, v, h in modes.get("light", [])}
    dark = {v: h for _, v, h in modes.get("dark", [])}
    names = {v: n for n, v, _ in modes.get("light", []) + modes.get("dark", [])}
    have = set(light) | set(dark)
    links = {}
    for role, cands in ROLE_LINKS.items():
        hit = next((c for c in cands if c in have), None)
        if hit:
            links[role] = hit

    css = []
    if light or links:
        css.append("/* semantic colours (light) and role variables that point at them */")
        css.append(":root{" + "".join(f"{v}:{h};" for v, h in light.items()) + "".join(f"{r}:var({t});" for r, t in links.items()) + "}")

    if want_dark:
        body = ["color-scheme:dark;"]
        for role, sc in scales.items():
            body.append("".join(f"--{role}-{s}:{sc[MIRROR[s]]};" for s in sorted(sc)))
        if dark:
            body.append("".join(f"{v}:{h};" for v, h in dark.items()))
        else:
            # no dark file: generated semantic values from the mirrored scales
            body.append("--surface:var(--neutral-50);--surface-muted:var(--neutral-100);--text:var(--neutral-950);"
                        "--text-muted:var(--neutral-700);--border:var(--neutral-200);")
            p4 = scales["primary"][400]
            body.append(f"--color-primary:{p4};--color-on-primary:{on_color(p4)};")
        body.append("--shadow-sm:0 1px 2px rgb(0 0 0/.4);--shadow-md:0 4px 12px -2px rgb(0 0 0/.5);--shadow-lg:0 16px 32px -8px rgb(0 0 0/.6);")
        block = "".join(body)
        css.append("/* dark theme: set data-theme=\"dark\" on <html> or a container */")
        css.append(f':root[data-theme="dark"],[data-theme="dark"]{{{block}}}')
        if cfg.get("dark_mode_follows_system"):
            css.append(f'@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{{block}}}}}')
        report.append("dark theme: " + ("values from the dark file" if dark else "generated from the colour scales")
                      + f", {len(scales)} scales mirrored, roles linked: {', '.join(links) or 'none'}")

    for mode, vals in (("light", light), ("dark", dark)):
        bg, fg = vals.get(links.get("--color-primary", "")), vals.get(links.get("--color-on-primary", ""))
        if bg and fg and bg.startswith("#") and fg.startswith("#"):
            from colors import contrast
            r = contrast(bg, fg)
            report.append(f"{mode}: text on brand {fg} on {bg} = {r:.2f}:1" + ("" if r >= 4.5 else "  FAILS 4.5:1"))
    info = {"light": modes.get("light", []), "dark": modes.get("dark", []), "names": names,
            "links": links, "dark_enabled": want_dark, "dark_from_file": bool(dark)}
    return "\n".join(css), info


def modes_table(info, esc):
    """Docs table: every semantic colour with its light and dark value."""
    if not info or not (info["light"] or info["dark"]):
        return ""
    dark = {v: h for _, v, h in info["dark"]}
    sw = lambda h: (f'<span style="display:inline-block;width:16px;height:16px;border-radius:4px;vertical-align:-3px;'
                    f'margin-inline-end:6px;border:1px solid rgb(0 0 0/.12);background:{h}"></span><code>{esc(h)}</code>') if h else "—"
    rows = "".join(f"<tr><td>{esc(n)}</td><td><code>{esc(v)}</code></td><td>{sw(h)}</td><td>{sw(dark.get(v))}</td></tr>"
                   for n, v, h in info["light"])
    return ('<p>Use these names in CSS. They switch with the theme: set <code>data-theme="dark"</code> on <code>&lt;html&gt;</code>.</p>'
            '<table class="tbl"><thead><tr><th>Token</th><th>CSS variable</th><th>Light</th><th>Dark</th></tr></thead>'
            f"<tbody>{rows}</tbody></table>")

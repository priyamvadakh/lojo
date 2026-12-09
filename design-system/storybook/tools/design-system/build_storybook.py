#!/usr/bin/env python3
"""Generate (or update) a Storybook project for the design system.

Usage:
  python3 build_storybook.py config.json PROJECT_DIR            # create, or update if it exists
  python3 build_storybook.py config.json PROJECT_DIR --force    # overwrite everything, edits lost

File ownership (so teams can change components safely):
  ALWAYS regenerated  src/tokens/*, src/foundations/*, .storybook/*
                      (driven by foundations in the config: colours, fonts, shape, style)
  WRITTEN ONCE        src/styles/components/*.css, src/components/**, src/patterns/*,
                      src/blocks/*, src/styles/custom.css, README.md, deploy files
                      (yours to edit; a rerun never overwrites them, it only adds new ones)

Result: npm install && npm run storybook      -> local docs at http://localhost:6006
        npm run build-storybook               -> static site in storybook-static/ for any domain
"""
import json, re, sys, shutil, pathlib, datetime
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import docs_pages, resource_pages, code as code_block  # noqa: E402
from build import (DEFAULTS, deep_merge, build_tokens, load_config, guideline_pages, pattern_pages,  # noqa: E402
                   block_pages, SITE_CSS, pretty, esc)
from components import CSS as COMPONENT_CSS, COMPONENTS, GROUPS  # noqa: E402

SB_VERSION = "^11.0.3"
HERE = pathlib.Path(__file__).parent
GROUP_TITLES = dict(GROUPS) | {"common": "Common", "forms": "Forms", "app": "App layout"}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def pascal(s):
    p = "".join(w.capitalize() for w in re.split(r"[^A-Za-z0-9]+", s) if w)
    return p if p and not p[0].isdigit() else "S" + p


class Writer:
    def __init__(self, root, force):
        self.root, self.force, self.log = pathlib.Path(root), force, {"generated": 0, "created": 0, "kept": 0}

    def gen(self, rel, text):
        """Always overwrite."""
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        self.log["generated"] += 1

    def once(self, rel, text):
        """Write only if missing (or --force)."""
        p = self.root / rel
        if p.exists() and not self.force:
            self.log["kept"] += 1
            return
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        self.log["created"] += 1


def split_component_css(css):
    """Split the starter CSS on its section headers -> {file_slug: css}."""
    parts = re.split(r"/\* -{5,} (.+?) -{5,} \*/", css)
    out = {}
    for i in range(1, len(parts), 2):
        out[slug(re.split(r"[:(]", parts[i])[0])] = f"/* {parts[i]} */\n" + parts[i + 1].strip() + "\n"
    return out


def fill(s, pfx, cfg):
    return (s.replace("PFX-", pfx + "-").replace("{SHORT}", esc(cfg["short_name"])).replace("{NAME}", esc(cfg["name"]))
            .replace("{TAGLINE}", esc(cfg["tagline"])).replace("{ORG}", esc(cfg["organization"]))
            .replace("{YEAR}", str(datetime.date.today().year)))


def story_file(c, pfx, depth, cfg):
    sub = lambda s: fill(s, pfx, cfg)
    md = [f"{c['summary']}", "", "**Anatomy**", ""] + [f"{i}. {a}" for i, a in enumerate(c["anatomy"], 1)]
    md += ["", "**Do**", ""] + [f"- {x}" for x in c["do"]] + ["", "**Don't**", ""] + [f"- {x}" for x in c["dont"]]
    md += ["", "**Accessibility**", ""] + [f"- {x}" for x in c["a11y"]]
    md += ["", "**Classes**: " + ", ".join(f"`{sub(x)}`" for x in c["classes"])]
    grp = GROUP_TITLES.get(c["group"], c["group"].title())
    up = "../" * depth
    lines = [f"// {c['name']} stories. Edit freely: this file is never overwritten by the generator.",
             f"import {{ init }} from '{up}.storybook/interactions.js';", "",
             "export default {",
             f"  title: {json.dumps(f'Components/{grp}/' + c['name'])},",
             "  tags: ['autodocs'],",
             f"  parameters: {{ docs: {{ description: {{ component: {json.dumps(sub(chr(10).join(md)))} }} }} }},",
             "  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],",
             "};", ""]
    used = set()
    for title, markup in c["demos"]:
        name = pascal(title)
        while name in used:
            name += "2"
        used.add(name)
        lines += [f"export const {name} = {{",
                  f"  name: {json.dumps(title)},",
                  f"  render: () => {json.dumps(pretty(sub(markup)))},",
                  "};", ""]
    # no RTL story: use the Direction switch in the toolbar
    if c["slug"] == "button":
        lines += PLAYGROUND_BUTTON.replace("PFX-", pfx + "-").splitlines()
    if c["slug"] == "badge":
        lines += PLAYGROUND_BADGE.replace("PFX-", pfx + "-").splitlines()
    return "\n".join(lines) + "\n"


PLAYGROUND_BUTTON = """
export const Playground = {
  args: { label: 'Continue', variant: 'primary', size: 'md', disabled: false, block: false },
  argTypes: {
    variant: { control: 'select', options: ['primary', 'secondary', 'outline', 'ghost', 'neutral', 'danger'] },
    size: { control: 'inline-radio', options: ['sm', 'md', 'lg'] },
  },
  render: ({ label, variant, size, disabled, block }) => {
    const cls = ['PFX-btn', variant !== 'primary' && `PFX-btn--${variant}`, size !== 'md' && `PFX-btn--${size}`, block && 'PFX-btn--block']
      .filter(Boolean).join(' ');
    return `<button class="${cls}" ${disabled ? 'disabled' : ''}>${label}</button>`;
  },
};
"""
PLAYGROUND_BADGE = """
export const Playground = {
  args: { label: 'Approved', tone: 'success' },
  argTypes: { tone: { control: 'select', options: ['primary', 'secondary', 'success', 'warning', 'error', 'neutral', 'solid'] } },
  render: ({ label, tone }) => `<span class="PFX-badge ${tone === 'primary' ? '' : 'PFX-badge--' + tone}">${label}</span>`,
};
"""


def html_story(title, stories, pfx, note):
    """A story file whose stories render HTML pages (foundations/patterns/blocks)."""
    sub = lambda s: s.replace("PFX-", pfx + "-")
    lines = [f"// {note}", "import { init } from '../../.storybook/interactions.js';", "",
             "export default {",
             f"  title: {json.dumps(title)},",
             "  parameters: { layout: 'padded' },",
             "  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],",
             "};", ""]
    for name, label, body in stories:
        page_html = json.dumps('<div class="page">' + sub(body) + '</div>')
        lines += [f"export const {name} = {{", f"  name: {json.dumps(label)},",
                  f"  render: () => {page_html},", "};", ""]
    return "\n".join(lines)



def intro_home(cfg, comp_count):
    """Home page in the shape of the standalone site: hero, get started, features, principles, timeline."""
    C = cfg["content"]
    link = lambda path: f'./?path={path}'
    entry = lambda path, t, d, cta: f'<a class="entry" href="{link(path)}" target="_top"><h3>{t}</h3><p>{d}</p><span>{cta} &rarr;</span></a>'
    pr = C.get("principles") or [["Consistent", "One way of doing things across every page."], ["Clear", "Every guideline has one purpose."]]
    feats = C.get("features") or [["WCAG 2.2 AA", "Keyboard support, visible focus and contrast built in."], ["Powered by tokens", "One source of truth for colour, type, space and component style."]]
    tl = C.get("timeline") or [[cfg["version"], "First release", "Tokens, guidelines, components and patterns."]]
    e = lambda x: str(x).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<div class="home"><div class="hero"><span class="PFX-badge PFX-badge--solid">Version {e(cfg["version"])}</span><h1>{e(cfg["name"])}</h1><p class="lead">{e(cfg["tagline"])}</p>'
            f'<div class="cta"><a class="PFX-btn PFX-btn--lg" href="{link("/story/docs--installation")}" target="_top">Documentation</a>'
            f'<a class="PFX-btn PFX-btn--lg PFX-btn--outline" href="{link("/story/foundations--typography")}" target="_top">Foundations</a></div></div>'
            f'<h2>Get started</h2><div class="grid3">'
            + entry("/story/blocks--app-shell", "Blocks", "Ready-made app screens built from the components.", "Explore blocks")
            + entry("/docs/components-common-button--docs", "Components", f"{comp_count} accessible components, styled by the tokens.", "Browse components")
            + entry("/story/foundations--colour-system", "Foundations", "Colour, type, icons, content, spacing and accessibility.", "Read foundations")
            + '</div><h2>Features</h2><div class="grid3">' + "".join(f'<div class="tile"><b>{e(a)}</b><p>{e(b)}</p></div>' for a, b in feats) + '</div>'
            + '<h2>Principles</h2><div class="grid4">' + "".join(f'<div class="tile principle"><b>{e(a)}</b><p>{e(b)}</p></div>' for a, b in pr) + '</div>'
            + '<h2>Timeline</h2><ol class="PFX-timeline">' + "".join(f"<li><time>{e(v)}</time><h4>{e(t)}</h4><p class='PFX-hint'>{e(d)}</p></li>" for v, t, d in tl) + '</ol>'
            + f'<div class="band"><h2>Always improving</h2><p>See the roadmap, report an issue, or suggest a change.</p><a class="PFX-btn PFX-btn--secondary" href="{link("/story/resources--roadmap")}" target="_top">Roadmap</a></div></div>')


def theme_obj(cfg, scales):
    """Storybook theme in the colours and fonts of the design system (manager and docs)."""
    n, p = scales["neutral"], scales["primary"]
    f = cfg["fonts"]
    return json.dumps({
        "base": "light", "colorPrimary": cfg["colors"]["primary"], "colorSecondary": p[600],
        "appBg": "#FFFFFF", "appContentBg": "#FFFFFF", "appPreviewBg": "#FFFFFF", "appBorderColor": n[200], "appBorderRadius": 12,
        "barBg": "#FFFFFF", "barTextColor": n[600], "barSelectedColor": n[900], "barHoverColor": n[900],
        "textColor": n[900], "textMutedColor": n[600], "textInverseColor": "#FFFFFF",
        "inputBg": "#FFFFFF", "inputBorder": n[300], "inputTextColor": n[900], "inputBorderRadius": 10,
        "fontBase": f"'{f['body']}', system-ui, sans-serif", "fontCode": f"'{f['mono']}', monospace",
    }, indent=2)


def manager_js(cfg, scales, root, cfg_path):
    """Sidebar and toolbar set up like the docs site: logo + name, section headings, no extra tools."""
    import base64
    title = cfg.get("short_name") or cfg["name"]
    logo = cfg.get("logo")
    img = ""
    if logo:
        lp = pathlib.Path(logo)
        lp = lp if lp.is_absolute() else pathlib.Path(cfg_path).parent / lp
        if lp.exists():
            mime = "image/svg+xml" if lp.suffix == ".svg" else "image/png"
            img = f'<img src="data:{mime};base64,{base64.b64encode(lp.read_bytes()).decode()}" width="30" height="30" alt="" style="border-radius:8px">'
    if not img:
        img = (f'<span style="width:30px;height:30px;border-radius:9px;display:inline-block;'
               f'background:linear-gradient(135deg,{cfg["colors"]["primary"]},{cfg["colors"]["secondary"]})"></span>')
    brand = (f'<span style="display:inline-flex;align-items:center;gap:10px;font:700 18px &quot;{cfg["fonts"]["heading"]}&quot;, sans-serif;'
             f'color:{scales["neutral"][900]}">{img}{esc(title)}</span>')
    theme = json.loads(theme_obj(cfg, scales))
    theme.update(brandTitle=brand, brandUrl="./", brandTarget="_self")
    return f"""// GENERATED: Storybook UI set up like the docs site. Do not edit: run `npm run tokens`.
import {{ addons }} from 'storybook/manager-api';
import {{ create }} from 'storybook/theming';

const PAGE = /^(introduction|foundations|patterns|blocks|docs|resources)--/;
const READ = /^(introduction|docs|resources)--/;

addons.setConfig({{
  theme: create({json.dumps(theme, indent=2)}),
  // Pages read like the docs site: no addon panel; no toolbar on pure reading pages.
  // Component stories keep the panel (controls, accessibility) and the toolbar.
  layoutCustomisations: {{
    showPanel: (state, value) => (PAGE.test(state.storyId || '') ? false : value),
    showToolbar: (state, value) => (READ.test(state.storyId || '') ? false : value),
  }},
  sidebar: {{ showRoots: false }},
  toolbar: {{
    'storybook/background': {{ hidden: true }},
    'storybook/outline': {{ hidden: true }},
    'storybook/measure-addon': {{ hidden: true }},
    'storybook/viewport': {{ hidden: true }},
    zoom: {{ hidden: true }},
    eject: {{ hidden: true }},
    copy: {{ hidden: true }},
  }},
}});
"""


def manager_head(cfg, scales):
    """Sidebar look of the docs site: quiet section headings, soft selected item."""
    n, p = scales["neutral"], scales["primary"]
    return f"""<!-- GENERATED: sidebar styling like the docs site. Do not edit: run `npm run tokens`. -->
<style>
  #storybook-explorer-tree .sidebar-item[data-selected="true"],
  #storybook-explorer-tree .sidebar-item[data-selected="true"]::before,
  #storybook-explorer-tree .sidebar-item[data-selected="true"]::after {{ background: {n[100]} !important; background-color: {n[100]} !important; }}
  #storybook-explorer-tree .sidebar-item[data-selected="true"] span,
  #storybook-explorer-tree .sidebar-item[data-selected="true"] svg {{ color: {n[900]} !important; font-weight: 600; }}
  #storybook-explorer-tree .sidebar-item:not([data-selected="true"]):hover,
  #storybook-explorer-tree .sidebar-item:not([data-selected="true"]):hover::before,
  #storybook-explorer-tree .sidebar-item:not([data-selected="true"]):hover::after {{ background: {n[50]} !important; background-color: {n[50]} !important; }}
  #storybook-explorer-tree .sidebar-item:not([data-selected="true"]):hover span {{ color: {n[900]} !important; }}
  #storybook-explorer-tree .sidebar-item svg {{ color: {n[500]} !important; }}
  #storybook-explorer-tree .sidebar-item[data-nodetype="root"] span {{ text-transform: uppercase; letter-spacing: .06em; font-size: 11px; font-weight: 700; color: {n[600]}; }}
</style>
"""


def sb_docs_pages(cfg):
    """Docs section: how to use the system from this Storybook project."""
    pages = docs_pages(cfg)
    p = cfg["class_prefix"]
    install = ("docs/installation", "Installation", "Add the tokens and component styles to any project.",
               h2s("1. Add the styles") + code_block("<!-- or import them in your main stylesheet -->\n<link rel=\"stylesheet\" href=\"design-system/src/tokens/tokens.css\">\n<link rel=\"stylesheet\" href=\"design-system/src/styles/components/index.css\">")
               + h2s("2. Use components") + code_block(f'<button class="{p}-btn">Continue</button>')
               + h2s("3. Use tokens in your own CSS") + code_block(".my-panel {\n  background: var(--primary-50);\n  border-radius: var(--card-radius);\n  padding: var(--space-6);\n}")
               + h2s("Icons") + '<p>Icons are <a class="PFX-link" href="https://lucide.dev" target="_blank" rel="noopener">Lucide</a>. Add the Lucide script and write <code>&lt;i data-lucide="name"&gt;&lt;/i&gt;</code>.</p>'
               + h2s("Work on the design system") + '<table class="tbl"><tbody>'
               + "".join(f"<tr><td><code>{a}</code></td><td>{b}</td></tr>" for a, b in [
                   ("npm run storybook", "Start Storybook on port 6006"), ("npm run tokens", "Rebuild tokens, foundations and these docs from the config"),
                   ("npm run build-storybook", "Build the static Storybook to deploy"), ("npm run site", "Build the single-page docs site")]) + "</tbody></table>"
               + h2s("Design tools") + '<p><code>tokens.json</code> uses the W3C design-token format. Import it into Figma with Tokens Studio or a variables import plugin.</p>')
    return [install] + [x for x in pages if x[0] != "docs/installation"]


def sb_resource_pages(cfg):
    pages = []
    for route, t, lead, b in resource_pages(cfg):
        if route == "resources/assets":
            b = ('<ul class="list"><li><a class="PFX-link" href="./tokens/tokens.css" download>tokens.css</a>: tokens and component variables</li>'
                 '<li><a class="PFX-link" href="./tokens/tokens.json" download>tokens.json</a>: design tokens for Figma (W3C format)</li>'
                 '<li><a class="PFX-link" href="./tokens/figma-variables.json" download>figma-variables.json</a>: variable collections and styles for a Figma library</li></ul>')
        if route == "resources/roadmap" and cfg["content"].get("roadmap"):
            tone = {"Now": "success", "Next": "warning", "Later": "neutral"}
            b = '<div class="grid3">' + "".join(
                f'<div class="tile"><span class="PFX-badge PFX-badge--{tone.get(w, "neutral")}">{esc(w)}</span><p>{esc(x)}</p></div>'
                for w, x in cfg["content"]["roadmap"]) + '</div>'
        pages.append((route, t, lead, b))
    return pages


def h2s(t):
    return f'<h2 id="{t.lower().replace(" ", "-")}">{esc(t)}</h2>'


SB_DOCS_CSS = """
/* ---- Storybook docs pages laid out like the docs site */
.sbdocs-wrapper{padding:2rem 3rem 5rem !important;background:var(--surface) !important}
/* dark theme: Storybook paints the docs page and story previews white; follow the theme instead */
[data-theme=dark] body,[data-theme=dark] .sbdocs,[data-theme=dark] .sbdocs-wrapper{background:var(--surface) !important;color:var(--text)}
[data-theme=dark] .docs-story,[data-theme=dark] .docs-story > div:first-child{background:var(--surface) !important}
[data-theme=dark] .docs-story{border-color:var(--border) !important}
.sbdocs-content{max-width:1040px !important}
.sbdocs,.sbdocs p,.sbdocs li{font-family:var(--font-body)}
.docs-page .lead p{margin:0}
.docs-page h2{font-family:var(--font-heading)}
.docs-page .docs-stories h3{font:600 var(--text-lg)/1.3 var(--font-heading);margin:2rem 0 .75rem;color:var(--text)}
.docs-page .docs-stories > div > h2:empty{display:none}
.docs-page .docs-story,.docs-page .sb-story{border-radius:var(--radius-lg)}
.docs-page .docs-story{box-shadow:none !important;border-radius:var(--radius-lg) !important;overflow:hidden}
.docs-page .docs-stories h2{display:none}
.docs-page .dd ul{margin:0}
.docs-page code{font-family:var(--font-mono);font-size:.85em;background:var(--surface-muted);padding:.1em .35em;border-radius:4px}
"""

def main(cfg_path, root, force=False):
    report = []
    cfg, raw = load_config(cfg_path, report)
    pfx = cfg["class_prefix"].strip("-") or "ds"
    W = Writer(root, force)
    report.insert(0, f"{cfg['name']} v{cfg['version']} - storybook build {datetime.date.today()}")
    tokens_css, dtcg, scales, bases, st = build_tokens(cfg, report)
    sub = lambda s: s.replace("PFX-", pfx + "-")

    # ---- components config (exclude / override / add)
    cc = cfg["components"]
    comps = [dict(c) for c in COMPONENTS if c["slug"] not in set(cc.get("exclude", []))]
    for c in comps:
        c.update(cc.get("override", {}).get(c["slug"], {}))
    for a in cc.get("add", []):
        a = dict(a)
        for k in ("anatomy", "do", "dont", "a11y", "classes"):
            a.setdefault(k, [])
        a.setdefault("summary", "")
        a["demos"] = [tuple(d) for d in a.get("demos", [])] or [("Default", f'<div class="PFX-{a["slug"]}">{esc(a["name"])}</div>')]
        comps.append(a)

    # ---- ALWAYS regenerated: tokens + foundations + storybook config
    # keep the source tokens file inside the project so `npm run tokens` can re-import it
    if raw.get("tokens_file"):
        src = pathlib.Path(raw["tokens_file"])
        src = src if src.is_absolute() else pathlib.Path(cfg_path).parent / src
        dst = W.root / "tokens" / src.name
        if src.resolve() != dst.resolve():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        raw = dict(raw, tokens_file=f"tokens/{src.name}")
    W.gen("design-system.config.json", json.dumps(raw, indent=2, ensure_ascii=False))
    W.gen("src/tokens/tokens.css", "/* GENERATED from design-system.config.json. Do not edit: run `npm run tokens`. */\n" + tokens_css + "\n")
    W.gen("src/tokens/tokens.json", json.dumps(dtcg, indent=2))
    W.gen("src/tokens/figma-variables.json", json.dumps(cfg["_figma"], indent=2))
    W.gen("tools/design-system/export-icons.mjs", (HERE / "export-icons.mjs").read_text(encoding="utf-8"))
    W.gen(".storybook/docs.css", "/* Styles for documentation pages only. */\n" + sub(SITE_CSS) + SB_DOCS_CSS)
    W.gen(".storybook/docs-page.js", (HERE / "docs-page.js").read_text(encoding="utf-8"))
    W.gen(".storybook/manager-head.html", manager_head(cfg, scales))
    W.gen(".storybook/interactions.js", (HERE / "interactions.js").read_text(encoding="utf-8").replace("PFX-", pfx + "-"))

    g = guideline_pages(cfg, scales, bases, st)
    W.gen("src/foundations/Foundations.stories.js",
          html_story("Foundations", [(pascal(t), t, f'<p class="crumbs">Foundations</p><h1>{t}</h1><p class="lead">{lead}</p>' + b) for _, t, lead, b in g], pfx,
                     "GENERATED from the config (colours, fonts, spacing). Do not edit: run `npm run tokens`."))

    for sec, pages in (("Docs", sb_docs_pages(cfg)), ("Resources", sb_resource_pages(cfg))):
        W.gen(f"src/{sec.lower()}/{sec}.stories.js",
              html_story(sec, [(pascal(t), t, f'<p class="crumbs">{sec}</p><h1>{t}</h1><p class="lead">{lead}</p>' + b) for _, t, lead, b in pages], pfx,
                         "GENERATED from the config. Do not edit: run `npm run tokens`.").replace("'../../.storybook/", "'../../.storybook/"))

    fams = sorted({cfg["fonts"]["heading"], cfg["fonts"]["body"], cfg["fonts"]["mono"]} | ({cfg["fonts"]["body_fallback"]} if cfg["fonts"].get("body_fallback") else set()) | ({cfg["fonts"]["arabic"]} if cfg["rtl"] and cfg["fonts"].get("arabic") else set()))
    font_link = ""
    if cfg["fonts"].get("load_google_fonts", True):
        q = "&".join(f"family={n.replace(' ', '+')}:wght@400;500;600;700" for n in fams if n)
        font_link = f'<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{q}&display=swap">\n'
    W.gen(".storybook/preview-head.html", f"<!-- GENERATED: fonts from the config -->\n{font_link}")
    W.gen(".storybook/main.js", """// GENERATED by the design-system builder.
export default {
  stories: ['../src/**/*.mdx', '../src/**/*.stories.js'],
  addons: ['@storybook/addon-docs', '@storybook/addon-a11y'],
  framework: { name: '@storybook/html-vite', options: {} },
  staticDirs: [{ from: '../src/tokens', to: '/tokens' }],
  features: { sidebarOnboardingChecklist: false, menuOnboardingChecklist: false },
  // Storybook 11 reads the sidebar order here (preview.js storySort is ignored).
  storySorts: [{ order: ['Introduction', 'Foundations', 'Components', ['Common', 'Forms', 'App layout', 'Custom'], 'Patterns', 'Blocks', 'Docs', 'Resources'] }],
};
""")
    theme_js = theme_obj(cfg, scales)
    dark_on = (cfg.get("_modes") or {}).get("dark_enabled")
    theme_initial = ", theme: 'light'" if dark_on else ""
    theme_type = ("\n    theme: {\n      description: 'Colour theme',\n      toolbar: { title: 'Theme', icon: 'mirror', "
                  "items: [{ value: 'light', title: 'Light', icon: 'sun' }, { value: 'dark', title: 'Dark', icon: 'moon' }], dynamicTitle: true },\n    },") if dark_on else ""

    theme_apply = ("\n      const theme = ctx.globals.theme || 'light';\n"
                   "      if (theme === 'dark') document.documentElement.setAttribute('data-theme', 'dark');\n"
                   "      else document.documentElement.removeAttribute('data-theme');") if dark_on else ""
    W.gen(".storybook/preview.js", f"""// GENERATED by the design-system builder.
import '../src/tokens/tokens.css';
import '../src/styles/components/index.css';
import '../src/styles/custom.css';
import './docs.css';
import {{ create }} from 'storybook/theming';
import {{ DocsPage }} from './docs-page.js';

export default {{
  parameters: {{
    layout: 'padded',
    docs: {{ page: DocsPage, theme: create({theme_js}) }},
    controls: {{ expanded: true }},
    a11y: {{ test: 'todo' }},
    options: {{ storySort: {{ order: ['Introduction', 'Foundations', 'Components', ['Common', 'Forms', 'App layout', 'Custom'], 'Patterns', 'Blocks', 'Docs', 'Resources'] }} }},
  }},
  globalTypes: {{
    direction: {{
      description: 'Text direction',
      toolbar: {{ title: 'Direction', icon: 'transfer', items: [{{ value: 'ltr', title: 'LTR (English)' }}, {{ value: 'rtl', title: 'RTL (Arabic)' }}], dynamicTitle: true }},
    }},{theme_type}
  }},
  initialGlobals: {{ direction: 'ltr'{theme_initial} }},
  decorators: [
    (story, ctx) => {{
      const dir = ctx.globals.direction || 'ltr';
      document.documentElement.dir = dir;
      document.documentElement.lang = dir === 'rtl' ? 'ar' : 'en';{theme_apply}
      return story();
    }},
  ],
}};
""")
    W.gen(".storybook/manager.js", manager_js(cfg, scales, W.root, cfg_path))

    # ---- WRITTEN ONCE: component CSS (one file per section)
    css_parts = split_component_css(COMPONENT_CSS)
    for name, css in css_parts.items():
        W.once(f"src/styles/components/{name}.css", sub(css))
    W.once("src/styles/custom.css", f"/* Your overrides. Loaded last, so it wins.\n   Example:\n   .{pfx}-btn {{ letter-spacing: .02em; }}\n*/\n")

    # ---- WRITTEN ONCE: one story file per component
    for c in comps:
        grp = slug(GROUP_TITLES.get(c["group"], c["group"]))
        W.once(f"src/components/{grp}/{c['slug']}.stories.js", story_file(c, pfx, 3, cfg))
    # new custom components get a starter stylesheet
    for a in cc.get("add", []):
        W.once(f"src/styles/components/{a['slug']}.css", f"/* {a['name']} */\n.{pfx}-{a['slug']} {{\n  /* use tokens: var(--color-primary), var(--radius-md), var(--space-4) */\n}}\n")

    existing = sorted(p.name for p in (W.root / "src/styles/components").glob("*.css") if p.name != "index.css")
    W.gen("src/styles/components/index.css",
          "/* GENERATED list of component stylesheets. Add a .css file in this folder and run `npm run tokens`. */\n"
          + "".join(f"@import './{n}';\n" for n in existing))

    # ---- WRITTEN ONCE: patterns + blocks
    W.once("src/patterns/Patterns.stories.js",
           html_story("Patterns", [(pascal(t), t, f'<h1>{t}</h1><p class="lead">{lead}</p>' + b) for _, t, lead, b in pattern_pages(cfg)], pfx,
                      "Patterns. Edit freely: never overwritten."))
    W.once("src/blocks/Blocks.stories.js",
           html_story("Blocks", [(pascal(t), t, b) for _, t, _, b in block_pages()], pfx, "Blocks. Edit freely: never overwritten."))

    # ---- intro page (regenerated: name/version/tagline)
    W.gen("src/Introduction.stories.js", html_story("Introduction", [("Home", "Home", intro_home(cfg, len(comps)))], pfx,
          "GENERATED from the config (name, tagline, content). Do not edit: run `npm run tokens`.").replace("'../../.storybook/", "'../.storybook/"))
    old_intro = W.root / "src" / "Introduction.mdx"
    if old_intro.exists():
        old_intro.unlink()

    # ---- project files (written once)
    W.once("package.json", json.dumps({
        "name": slug(cfg["name"]), "version": cfg["version"], "private": True, "type": "module",
        "scripts": {
            "storybook": "storybook dev -p 6006",
            "build-storybook": "storybook build -o storybook-static",
            "tokens": "python3 tools/design-system/build_storybook.py design-system.config.json .",
            "site": "python3 tools/design-system/build.py design-system.config.json site",
            "icons": "node tools/design-system/export-icons.mjs src/tokens/figma-variables.json src/tokens/icons",
        },
        "devDependencies": {"storybook": SB_VERSION, "@storybook/html-vite": SB_VERSION,
                            "@storybook/addon-docs": SB_VERSION, "@storybook/addon-a11y": SB_VERSION, "vite": "^7.0.0"},
        "dependencies": {"lucide": "^" + cfg["icons"].get("version", "1.89.0")},
    }, indent=2))
    W.once(".gitignore", "node_modules\nstorybook-static\nsite\n__pycache__\n")
    W.once("netlify.toml", '[build]\n  command = "npm run build-storybook"\n  publish = "storybook-static"\n')
    W.once("vercel.json", json.dumps({"buildCommand": "npm run build-storybook", "outputDirectory": "storybook-static"}, indent=2))
    # GitHub Pages workflow: GitHub only reads .github/ at the repo root.
    git_root = next((p for p in [W.root.resolve(), *W.root.resolve().parents] if (p / ".git").exists()), None)
    sub_dir = W.root.resolve().relative_to(git_root).as_posix() if git_root and git_root != W.root.resolve() else ""
    wd = f"\n    defaults:\n      run:\n        working-directory: {sub_dir}" if sub_dir else ""
    static = f"{sub_dir}/storybook-static" if sub_dir else "storybook-static"
    lock = f"{sub_dir}/package-lock.json" if sub_dir else "package-lock.json"
    workflow = f"""name: Deploy Storybook
on:
  push:
    branches: [main]{chr(10) + "    paths: ['" + sub_dir + "/**']" if sub_dir else ""}
permissions:
  contents: read
  pages: write
  id-token: write
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: {{ name: github-pages }}{wd}
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: {{ node-version: 22, cache: npm, cache-dependency-path: {lock} }}
      - run: npm ci || npm install
      - run: npm run build-storybook
      - uses: actions/upload-pages-artifact@v3
        with: {{ path: {static} }}
      - uses: actions/deploy-pages@v4
"""
    if sub_dir:
        wf = git_root / ".github/workflows/deploy-design-system.yml"
        if not wf.exists() or W.force:
            wf.parent.mkdir(parents=True, exist_ok=True)
            wf.write_text(workflow, encoding="utf-8")
            W.log["created"] += 1
        report.append(f"inside git repo {git_root.name}: design system in '{sub_dir}/', workflow at .github/workflows/deploy-design-system.yml")
        report.append(f"Netlify/Vercel: set the base directory to '{sub_dir}'")
    else:
        W.once(".github/workflows/deploy-storybook.yml", workflow)

    W.once("README.md", f"""# {cfg['name']}

Design system documentation in Storybook.

## Run
```bash
npm install
npm run storybook          # http://localhost:6006
npm run build-storybook    # static site in storybook-static/
```

## Change the foundations (colours, fonts, radius, style)
1. Edit `design-system.config.json`.
2. Run `npm run tokens`.
Only tokens, foundations and Storybook config are regenerated. Your component files are kept.

## Change a component
- Look: edit `src/styles/components/<name>.css`, or add overrides in `src/styles/custom.css`.
- Docs and examples: edit `src/components/<group>/<name>.stories.js`.
- New component: add it to `components.add` in the config and run `npm run tokens`.
  You get a starter story and stylesheet to fill in.

## Publish on your own domain
- **Netlify / Vercel**: connect the repo. Settings are in `netlify.toml` / `vercel.json`. Add your domain in the host's settings.
- **GitHub Pages**: push to `main`; `.github/workflows/deploy-storybook.yml` deploys it. Turn on Pages (source: GitHub Actions) and add your domain.
- **Any server**: upload the `storybook-static/` folder.

## Use in apps
Copy `src/tokens/tokens.css` and `src/styles/` into the app, or load them from your Storybook domain at `/tokens/tokens.css`.
""")

    # ---- generator copy, so the project can rebuild itself
    tools = W.root / "tools/design-system"
    tools.mkdir(parents=True, exist_ok=True)
    if tools.resolve() != HERE.resolve():
        for f in ("build.py", "build_storybook.py", "colors.py", "components.py", "import_tokens.py", "extract_prototype.py", "figma_export.py", "color_modes.py", "docs-page.js", "export-icons.mjs", "interactions.js"):
            shutil.copy2(HERE / f, tools / f)

    report.append(f"components: {len(comps)} | files generated {W.log['generated']}, created {W.log['created']}, kept (your edits) {W.log['kept']}")
    (W.root / "report.txt").write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    main(args[0], args[1], force="--force" in sys.argv)

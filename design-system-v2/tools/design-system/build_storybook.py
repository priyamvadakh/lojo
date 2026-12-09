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
    lines += ["export const RTL = {",
              f"  render: () => `<div dir=\"rtl\" lang=\"ar\">${{{json.dumps(pretty(sub(c['demos'][0][1])))}}}</div>`,",
              "};", ""]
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
    W.gen(".storybook/docs.css", "/* Styles for documentation pages only. */\n" + sub(SITE_CSS))
    W.gen(".storybook/interactions.js", (HERE / "interactions.js").read_text(encoding="utf-8").replace("PFX-", pfx + "-"))

    g = guideline_pages(cfg, scales, bases, st)
    W.gen("src/foundations/Foundations.stories.js",
          html_story("Foundations", [(pascal(t), t, b) for _, t, _, b in g], pfx,
                     "GENERATED from the config (colours, fonts, spacing). Do not edit: run `npm run tokens`."))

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
};
""")
    W.gen(".storybook/preview.js", f"""// GENERATED by the design-system builder.
import '../src/tokens/tokens.css';
import '../src/styles/components/index.css';
import '../src/styles/custom.css';
import './docs.css';

export default {{
  parameters: {{
    layout: 'padded',
    controls: {{ expanded: true }},
    a11y: {{ test: 'todo' }},
    options: {{ storySort: {{ order: ['Introduction', 'Foundations', 'Components', ['Common', 'Forms', 'App layout', 'Custom'], 'Patterns', 'Blocks'] }} }},
  }},
  globalTypes: {{
    direction: {{
      description: 'Text direction',
      toolbar: {{ title: 'Direction', icon: 'transfer', items: [{{ value: 'ltr', title: 'LTR (English)' }}, {{ value: 'rtl', title: 'RTL (Arabic)' }}], dynamicTitle: true }},
    }},
  }},
  initialGlobals: {{ direction: 'ltr' }},
  decorators: [
    (story, ctx) => {{
      const dir = ctx.globals.direction || 'ltr';
      document.documentElement.dir = dir;
      document.documentElement.lang = dir === 'rtl' ? 'ar' : 'en';
      return story();
    }},
  ],
}};
""")
    W.gen(".storybook/manager.js", f"""// GENERATED: Storybook UI branding from the config.
import {{ addons }} from 'storybook/manager-api';
import {{ create }} from 'storybook/theming';

addons.setConfig({{
  theme: create({{
    base: 'light',
    brandTitle: {json.dumps(cfg['name'])},
    colorPrimary: {json.dumps(cfg['colors']['primary'])},
    colorSecondary: {json.dumps(cfg['colors']['primary'])},
    fontBase: {json.dumps("'" + cfg['fonts']['body'] + "', system-ui, sans-serif")},
    fontCode: {json.dumps("'" + cfg['fonts']['mono'] + "', monospace")},
  }}),
}});
""")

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
    W.gen("src/Introduction.mdx", f"""import {{ Meta }} from '@storybook/addon-docs/blocks';

<Meta title="Introduction" />

# {cfg['name']}

**Version {cfg['version']}** · {cfg['organization']}

{cfg['tagline']}

## What is inside

- **Foundations**: colour, typography, iconography, imagery, content, layout and spacing, actions, mobile, accessibility.
- **Components**: {len(comps)} accessible components in Common, Forms and App layout groups.
- **Patterns**: address, phone, currency, date, ID and name formats.
- **Blocks**: ready-made app screens: shell, list, dashboard, form, settings.

## Use it in a project

```html
<link rel="stylesheet" href="/tokens/tokens.css">
<button class="{pfx}-btn"><i data-lucide="plus" class="{pfx}-icon" aria-hidden="true"></i>Continue</button>
```

Icons come from [Lucide](https://lucide.dev): `npm install lucide` (or `lucide-react` in React apps).

Use the **Direction** button in the toolbar to check every component in RTL.
""")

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
        for f in ("build.py", "build_storybook.py", "colors.py", "components.py", "import_tokens.py", "extract_prototype.py", "figma_export.py", "export-icons.mjs", "interactions.js"):
            shutil.copy2(HERE / f, tools / f)

    report.append(f"components: {len(comps)} | files generated {W.log['generated']}, created {W.log['created']}, kept (your edits) {W.log['kept']}")
    (W.root / "report.txt").write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    main(args[0], args[1], force="--force" in sys.argv)

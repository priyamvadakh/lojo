# lojo Design System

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

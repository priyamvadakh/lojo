// GENERATED: Storybook UI set up like the docs site. Do not edit: run `npm run tokens`.
import { addons } from 'storybook/manager-api';
import { create } from 'storybook/theming';

const PAGE = /^(introduction|foundations|patterns|blocks|docs|resources)--/;
const READ = /^(introduction|docs|resources)--/;

addons.setConfig({
  theme: create({
  "base": "light",
  "colorPrimary": "#C63C54",
  "colorSecondary": "#C63C54",
  "appBg": "#FFFFFF",
  "appContentBg": "#FFFFFF",
  "appPreviewBg": "#FFFFFF",
  "appBorderColor": "#DFD9D6",
  "appBorderRadius": 12,
  "barBg": "#FFFFFF",
  "barTextColor": "#776A63",
  "barSelectedColor": "#37302B",
  "barHoverColor": "#37302B",
  "textColor": "#37302B",
  "textMutedColor": "#776A63",
  "textInverseColor": "#FFFFFF",
  "inputBg": "#FFFFFF",
  "inputBorder": "#C9C0BB",
  "inputTextColor": "#37302B",
  "inputBorderRadius": 10,
  "fontBase": "'Geist', system-ui, sans-serif",
  "fontCode": "'Geist Mono', monospace",
  "brandTitle": "<span style=\"display:inline-flex;align-items:center;gap:10px;font:700 18px &quot;Outfit&quot;, sans-serif;color:#37302B\"><img src=\"data:image/svg+xml;base64,PD94bWwgdmVyc2lvbj0iMS4wIiBlbmNvZGluZz0iVVRGLTgiPz4KPHN2ZyBpZD0iTGF5ZXJfMiIgZGF0YS1uYW1lPSJMYXllciAyIiB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA5MC43MSA5MC43MSI+CiAgPGRlZnM+CiAgICA8c3R5bGU+CiAgICAgIC5jbHMtMSB7CiAgICAgICAgZmlsbDogI2ZmZmZmZjsKICAgICAgfQoKICAgICAgLmNscy0yIHsKICAgICAgICBmaWxsOiAjYzYzYzU0OwogICAgICB9CiAgICA8L3N0eWxlPgogIDwvZGVmcz4KICA8ZyBpZD0iTGF5ZXJfMS0yIiBkYXRhLW5hbWU9IkxheWVyIDEiPgogICAgPGc+CiAgICAgIDxyZWN0IGNsYXNzPSJjbHMtMiIgd2lkdGg9IjkwLjcxIiBoZWlnaHQ9IjkwLjcxIiByeD0iMTUuNjciIHJ5PSIxNS42NyIvPgogICAgICA8cGF0aCBjbGFzcz0iY2xzLTEiIGQ9Ik03MS45NCwzNi4wM2MuNDktNC45NS0zLjU4LTkuNy04LjM0LTkuMjItLjk3LDAtMS4wNi0uNjctMS42NS0yLjEzLTMuMS02Ljc5LTExLjYzLTYuOTgtMTYuNTgtMi4zMy0uNjguNjgtMS4wNi43OC0xLjk0LjEtNi4xMS00LjY1LTE0LjE2LTEuNzUtMTUuNzEsNS40My0uMTkuODctLjc3LDEuMTYtMS45NCwxLjA3LTUuMjMtLjItOS42OSw0Ljc1LTguMDUsMTAuMDguNTksMS44NS4zLDIuMjMtMS4yNiwzLjQtNS41Miw0LjY1LTQuMDcsMTEuNTQsMi42MiwxNS4wMywxLjQ2LjY4LDEuNjUuNTgsMi4wNCwyLjQyLDEuMDYsNS40Myw2LjY5LDExLjQ1LDExLjA1LDExLjY0LDIuMzMuMTksMy43OS0xLjQ2LDUuMjQtMy43OCwyLjUyLTMuOTgsNi4xMS01LjI0LDkuNy0zLjIsNS43MiwzLjM5LDEwLjM3LDEuMTYsMTEuNzMtMy44OC4yLS45Ny4zOS0xLjA3LDEuMTctLjU4LDUuMTMsMy42OCwxMS4xNS4yOSwxMS45Mi01LjUzLjItMS44NC0uNDgtMi44MSwxLjA3LTMuNzgsNS45Mi0zLjQ5LDYuMjEtOS4yMi41OC0xMy4wOUM3Mi4zMywzNi44LDcxLjg1LDM2LjYxLDcxLjk0LDM2LjAzWiIvPgogICAgICA8cGF0aCBjbGFzcz0iY2xzLTIiIGQ9Ik02MS42NSw0NS4zMmMtLjAzLS43Ny42MS0xLjQsMS4xMS0xLjU0czEuNDYuMTUsMS42OSwxLjAxYy42NywzLjEtMS4zMyw2LjE3LTQuMzgsNy4yNS0yLjgsMS01Ljg5LS4xOS03LjYtMi41Ny0uMjUtLjM0LS4zMS0uNDctLjQ0LS45OS0uMTctMS4xOC42Ni0xLjY5Ljg5LTEuODFzLjk3LS40OCwxLjc1LjcyYy45NCwxLjY5LDIuNzIsMi4zOSw0LjQ1LDEuOEM2MC43MSw0OC42NSw2MS43MSw0Ny4wNyw2MS42NSw0NS4zMloiLz4KICAgIDwvZz4KICA8L2c+Cjwvc3ZnPg==\" width=\"30\" height=\"30\" alt=\"\" style=\"border-radius:8px\">lojo</span>",
  "brandUrl": "./",
  "brandTarget": "_self"
}),
  // Pages read like the docs site: no addon panel; no toolbar on pure reading pages.
  // Component stories keep the panel (controls, accessibility) and the toolbar.
  layoutCustomisations: {
    showPanel: (state, value) => (PAGE.test(state.storyId || '') ? false : value),
    showToolbar: (state, value) => (READ.test(state.storyId || '') ? false : value),
  },
  sidebar: { showRoots: false },
  toolbar: {
    'storybook/background': { hidden: true },
    'storybook/outline': { hidden: true },
    'storybook/measure-addon': { hidden: true },
    'storybook/viewport': { hidden: true },
    zoom: { hidden: true },
    eject: { hidden: true },
    copy: { hidden: true },
  },
});

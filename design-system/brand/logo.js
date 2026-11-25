import './logo.css';
export const ICON = 'brand/lojo-app-icon.svg';
export const ICON_OUTLINE = 'brand/lojo-app-icon-outline.svg';
export const CLOUD_MARK = 'brand/lojo-cloud-mark.svg';
export const CLOUD = 'brand/prototype/lojo-cloud.png';
/** The app icon on its own: brand red tile, filled white cloud */
export const LogoMark = ({ size = 44 } = {}) => `<img class="logo-mark" src="${ICON}" alt="lojo" width="${size}" height="${size}">`;
/** Outline version of the app icon: brand red tile, white cloud outline */
export const LogoMarkOutline = ({ size = 44 } = {}) => `<img class="logo-mark" src="${ICON_OUTLINE}" alt="lojo" width="${size}" height="${size}">`;
/** The cloud on its own in brand red, no tile (artwork is 90.71 × 73.57) */
export const LogoCloud = ({ size = 56 } = {}) => `<img class="logo-cloud" src="${CLOUD_MARK}" alt="lojo" width="${size}" height="${Math.round(size * 73.57 / 90.71)}">`;
/** Icon + wordmark, as used in the sidebar */
export const LogoLockup = ({ size = 26, fontSize = '' } = {}) =>
  `<span class="logo-lockup">${LogoMark({ size })}<b${fontSize ? ` style="font-size:${fontSize}"` : ''}>lojo.ai</b></span>`;

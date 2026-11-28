// Vercel Toolbar (comments, feature flags, layout shift tools) on every prototype page.
// The prototype is static HTML with no bundler, so this loads the same @vercel/toolbar
// version pinned in package.json as an ES module from jsDelivr. Bump both together.
// On Vercel deployments the toolbar works off the deployment itself; it only shows for
// signed-in Vercel team members.
import { mountVercelToolbar } from 'https://cdn.jsdelivr.net/npm/@vercel/toolbar@0.2.7/+esm';

try { mountVercelToolbar(); } catch (e) { /* never break the prototype over the toolbar */ }

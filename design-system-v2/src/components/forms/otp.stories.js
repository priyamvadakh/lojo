// OTP stories. Edit freely: this file is never overwritten by the generator.
import { init } from '../../../.storybook/interactions.js';

export default {
  title: "Components/Forms/OTP",
  tags: ['autodocs'],
  parameters: { docs: { description: { component: "Enters a one-time code, one digit per box.\n\n**Anatomy**\n\n1. Label\n2. Digit boxes\n3. Resend link\n\n**Do**\n\n- Move focus to the next box after each digit.\n- Allow paste of the full code.\n\n**Don't**\n\n- Do not expire the code in under 2 minutes.\n\n**Accessibility**\n\n- Each box has its own label.\n- Always left to right, also in RTL.\n\n**Classes**: `lojo-otp`" } } },
  decorators: [(story) => { const html = story(); requestAnimationFrame(() => init()); return html; }],
};

export const S6Digits = {
  name: "6 digits",
  render: () => "<div class=\"lojo-field\">\n  <span class=\"lojo-label\" id=\"otpl\">Enter the code we sent to your phone</span>\n  <div class=\"lojo-otp\" role=\"group\" aria-labelledby=\"otpl\" data-otp>\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 1\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 2\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 3\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 4\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 5\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 6\" autocomplete=\"one-time-code\">\n  </div>\n  <a class=\"lojo-link\" href=\"#\">Send a new code</a>\n</div>",
};

export const RTL = {
  render: () => `<div dir="rtl" lang="ar">${"<div class=\"lojo-field\">\n  <span class=\"lojo-label\" id=\"otpl\">Enter the code we sent to your phone</span>\n  <div class=\"lojo-otp\" role=\"group\" aria-labelledby=\"otpl\" data-otp>\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 1\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 2\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 3\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 4\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 5\" autocomplete=\"one-time-code\">\n    <input inputmode=\"numeric\" maxlength=\"1\" aria-label=\"Digit 6\" autocomplete=\"one-time-code\">\n  </div>\n  <a class=\"lojo-link\" href=\"#\">Send a new code</a>\n</div>"}</div>`,
};


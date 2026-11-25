/*
 * <lojo-mascot> — lojo brand characters with morphing shapes and expressions.
 *
 *   <lojo-mascot shape="cloud" expression="smile" size="160"></lojo-mascot>
 *
 *   el.shape = 'flame'        // body morphs to the new shape
 *   el.expression = 'wow'     // mouth morphs to the new expression
 *   el.mood('happy')          // preset: expression + a little motion
 *
 * Artwork is exported from the Figma library "Mascots" page (Mascot + Mascot / Mouth
 * components). Light lojo theme colours (border/brand, bg/peach-soft, border/accent), ink mouths. Mouths only, never eyes.
 * Morphing uses flubber (https://github.com/veltman/flubber), which must be loaded first.
 */
(function () {
  'use strict';

  // ---- theme tokens (Figma "Color" collection, Light mode) ----
  const TOKENS = {
    'bg/brand': '#C63C54', 'text/brand-highlight': '#E45A72', 'bg/accent': '#1E7A5C', 'bg/inverse': '#221D1A',
    'bg/peach-soft': '#FFD9D1', 'border/brand': '#F7C3CC', 'border/accent': '#D8F1E7',
    'text/on-brand': '#FFFFFF', 'text/primary': '#221D1A',
  };
  const cssVar = (t) => `var(--lojo-${t.replace('/', '-')}, ${TOKENS[t]})`;

  // ---- mouths: [x, y, path] inside the 48×32 mouth component ----
  const MOUTHS = {
    smile: [8.1, 5, 'M 24.4 4 C 24.3 2.1 26 0.5 27.3 0.1 C 28.5 -0.3 30.9 0.5 31.5 2.7 C 33.2 10.5 28.2 18.3 20.4 21 C 13.3 23.6 5.5 20.5 1.2 14.5 C 0.5 13.7 0.4 13.3 0.1 12 C -0.4 9 1.7 7.7 2.3 7.4 C 2.9 7.1 4.8 6.2 6.7 9.3 C 9.1 13.5 13.6 15.3 18 13.8 C 22 12.4 24.6 8.4 24.4 4 Z'],
    grin: [6.3, 8.3, 'M 30.6 1 C 31.5 -0.1 33.3 -0.3 34.5 0.6 C 35.6 1.5 35.8 3.3 34.9 4.5 C 29.7 11 24 15 17.7 15 C 11.5 15 5.8 11 0.6 4.5 C -0.3 3.3 -0.1 1.5 1 0.6 C 2.2 -0.3 4 -0.1 4.9 1 C 9.7 7.1 14 9.5 17.7 9.5 C 21.5 9.5 25.8 7.1 30.6 1 Z'],
    laugh: [6.5, 8, 'M 1.5 0 L 33.5 0 C 34.9 0 35.3 0.9 34.9 2.6 C 32.7 14.2 26.9 20 17.5 20 C 8.2 20 2.4 14.2 0.1 2.6 C -0.3 0.9 0.2 0 1.5 0 Z'],
    smirk: [9.2, 7.2, 'M 25.6 1.1 C 26.5 -0.1 28.2 -0.4 29.4 0.6 C 30.6 1.5 30.9 3.2 29.9 4.4 C 26.4 9.1 22.2 12.4 17.4 14.1 C 12.7 15.8 7.5 15.9 2 14.4 C 0.6 14 -0.3 12.5 0.1 11 C 0.5 9.6 2 8.7 3.5 9.1 C 8 10.3 12 10.2 15.6 8.9 C 19.1 7.6 22.5 5.1 25.6 1.1 Z'],
    calm: [12.3, 14.3, 'M 20.8 0 C 22.3 0 23.5 1.2 23.5 2.8 C 23.5 4.3 22.3 5.5 20.8 5.5 L 2.8 5.5 C 1.2 5.5 0 4.3 0 2.8 C 0 1.2 1.2 0 2.8 0 L 20.8 0 Z'],
    wow: [17, 8, 'M 7 18 C 10.9 18 14 14 14 9 C 14 4 10.9 0 7 0 C 3.1 0 0 4 0 9 C 0 14 3.1 18 7 18 Z'],
    // "oh" is a ring: the outer circle morphs, the hole is added once the morph lands
    oh: [15.8, 8.8, 'M 16.5 8.3 C 16.5 12.8 12.8 16.5 8.3 16.5 C 3.7 16.5 0 12.8 0 8.3 C 0 3.7 3.7 0 8.3 0 C 12.8 0 16.5 3.7 16.5 8.3 Z',
      'M 12 8.3 C 12 6.2 10.3 4.5 8.3 4.5 C 6.2 4.5 4.5 6.2 4.5 8.3 C 4.5 10.3 6.2 12 8.3 12 C 10.3 12 12 10.3 12 8.3 Z'],
    sad: [9.3, 14.3, 'M 14.7 0 C 19.7 0 24.4 2.5 28.7 6.8 C 29.8 7.9 29.8 9.6 28.7 10.7 C 27.6 11.8 25.9 11.8 24.8 10.7 C 21.1 7 17.8 5.5 14.7 5.5 C 11.7 5.5 8.4 7 4.7 10.7 C 3.6 11.8 1.9 11.8 0.8 10.7 C -0.3 9.6 -0.3 7.9 0.8 6.8 C 5.1 2.5 9.8 0 14.7 0 Z'],
  };

  // shapes in a 160×160 frame: [body token, x, y, d], detail|null, [mouth x, y, scale, mouth token]
  const S = {
    square: [['border/brand', 13.2, 13.3, 'M 80.2 1 L 22.2 16.6 C 6.2 20.8 -3.3 37.3 1 53.3 L 16.6 111.3 C 20.8 127.3 37.3 136.8 53.3 132.5 L 111.3 116.9 C 127.3 112.6 136.8 96.2 132.5 80.2 L 116.9 22.2 C 112.6 6.2 96.2 -3.3 80.2 1 Z'],
      null, [78.8, 91.2, 1.3, 'text/primary']],
    cloud: [['bg/peach-soft', 5.2, 19.3, 'M 136.5 39.1 C 137.6 27.6 128.2 16.6 117.1 17.7 C 114.9 17.7 114.7 16.1 113.3 12.8 C 106.1 -3 86.3 -3.4 74.9 7.4 C 73.3 8.9 72.4 9.2 70.4 7.6 C 56.2 -3.2 37.6 3.5 34 20.2 C 33.5 22.2 32.2 22.9 29.5 22.7 C 17.3 22.2 7 33.7 10.8 46 C 12.1 50.3 11.5 51.2 7.9 53.9 C -4.9 64.7 -1.6 80.7 13.9 88.8 C 17.3 90.3 17.8 90.1 18.7 94.4 C 21.1 107 34.2 120.9 44.3 121.4 C 49.7 121.8 53.1 118 56.4 112.6 C 62.3 103.4 70.6 100.4 78.9 105.2 C 92.2 113 103 107.9 106.1 96.2 C 106.6 93.9 107 93.7 108.8 94.8 C 120.7 103.4 134.7 95.5 136.5 82 C 136.9 77.7 135.4 75.5 138.9 73.2 C 152.7 65.1 153.3 51.9 140.3 42.9 C 137.4 40.9 136.3 40.4 136.5 39.1 Z'],
      null, [77.3, 71.4, 1.1, 'text/primary']],
    pill: [['border/accent', 7.3, 30.6, 'M 97 2.2 L 23.7 28.9 C 5 35.7 -4.6 56.3 2.2 75 C 9 93.7 29.6 103.3 48.3 96.5 L 121.6 69.8 C 140.3 63 149.9 42.4 143.1 23.7 C 136.3 5 115.7 -4.6 97 2.2 Z'],
      null, [78.8, 69.2, 1.3, 'text/primary']],
    circle: [['border/brand', 12, 12, 'M 68 136 C 105.6 136 136 105.6 136 68 C 136 30.4 105.6 0 68 0 C 30.4 0 0 30.4 0 68 C 0 105.6 30.4 136 68 136 Z'],
      null, [76.8, 91.2, 1.3, 'text/primary']],
    triangle: [['bg/peach-soft', 16.3, 22.2, 'M 50.1 12.2 C 59.2 -4.1 68.3 -4.1 77.3 12.2 L 123.6 95.4 C 131.7 110.3 127.1 117.8 109.7 117.8 L 17.7 117.8 C 0.4 117.8 -4.2 110.3 3.8 95.4 L 50.1 12.2 Z'],
      null, [74, 90, 1.3, 'text/primary']],
    flower: [['border/accent', 8.2, 8, 'M 71.8 0 C 88.4 0 101.8 13.4 101.8 30 C 101.8 31 101.8 31.9 101.7 32.9 C 105.4 31.3 109.4 30.4 113.7 30.4 C 130.3 30.4 143.7 43.8 143.7 60.4 C 143.7 74.8 133.6 86.7 120.2 89.7 C 124.9 95 127.7 102 127.7 109.6 C 127.7 126.2 114.3 139.6 97.7 139.6 C 86.7 139.6 77.1 133.7 71.8 124.8 C 66.6 133.7 57 139.6 46 139.6 C 29.4 139.6 16 126.2 16 109.6 C 16 102 18.8 95 23.5 89.7 C 10.1 86.7 0 74.8 0 60.4 C 0 43.8 13.4 30.4 30 30.4 C 34.3 30.4 38.3 31.3 42 32.9 C 41.9 31.9 41.8 31 41.8 30 C 41.8 13.4 55.3 0 71.8 0 Z'],
      null, [70, 86, 1.3, 'text/primary']],
    drop: [['border/brand', 20, 6, 'M 60 0 C 66 0 120 58 120 94 C 120 126 93 148 60 148 C 27 148 0 126 0 94 C 0 58 54 0 60 0 Z'],
      null, [72.8, 103.2, 1.3, 'text/primary']],
    arch: [['bg/peach-soft', 30, 23, 'M 0 50 C 0 36.7 5.3 24 14.6 14.6 C 24 5.3 36.7 0 50 0 C 63.3 0 76 5.3 85.4 14.6 C 94.7 24 100 36.7 100 50 L 100 100 C 100 109.3 95.3 114 86 114 L 14 114 C 4.7 114 0 109.3 0 100 L 0 50 Z'],
      null, [63.8, 85.2, 1.3, 'text/primary']],
    'half-circle': [['border/accent', 10, 39, 'M 0 70 C 0 51.4 7.4 33.6 20.5 20.5 C 33.6 7.4 51.4 0 70 0 C 88.6 0 106.4 7.4 119.5 20.5 C 132.6 33.6 140 51.4 140 70 C 140 78 136 82 128 82 L 12 82 C 4 82 0 78 0 70 Z'],
      null, [70.8, 75.2, 1.3, 'text/primary']],
    blob: [['border/brand', 16.4, 16.6, 'M 74.9 0.1 C 112.9 2.1 134.9 34.1 124.9 70.1 C 116.9 100.1 94.9 132.1 56.9 126.1 C 20.9 120.1 -5.1 96.1 0.9 60.1 C 6.9 24.1 36.9 -1.9 74.9 0.1 Z'],
      null, [70.8, 79.2, 1.3, 'text/primary']],
    star: [['bg/peach-soft', 12.4, 15.6, 'M 63.1 5 C 66.1 -1.7 69.1 -1.7 72.1 5 L 84.2 31.8 C 87.3 38.5 92.4 42.3 99.7 43.1 L 129 46.3 C 136.3 47.1 137.2 50 131.8 54.9 L 110 74.7 C 104.6 79.6 102.6 85.7 104.1 92.9 L 110.1 121.7 C 111.5 128.9 109.1 130.7 102.7 127 L 77.2 112.4 C 70.8 108.8 64.4 108.8 58.1 112.4 L 32.5 127 C 26.1 130.7 23.7 128.9 25.2 121.7 L 31.1 92.9 C 32.6 85.7 30.7 79.6 25.2 74.7 L 3.5 54.9 C -2 50 -1 47.1 6.3 46.3 L 35.5 43.1 C 42.8 42.3 48 38.5 51 31.8 L 63.1 5 Z'],
      null, [50.8, 73.2, 1.3, 'text/primary']],
    heart: [['border/accent', 12, 21, 'M 68 118 C 32 94 0 72 0 40 C 0 16 18 0 38 0 C 52 0 62 8 68 18 C 74 8 84 0 98 0 C 118 0 136 16 136 40 C 136 72 104 94 68 118 Z'],
      null, [60.8, 61.2, 1.3, 'text/primary']],
    bean: [['border/brand', 16.1, 21, 'M 32.2 6.4 C 62.2 -9.6 96.2 6.4 116.2 32.4 C 136.2 58.4 130.2 100.4 98.2 114.4 C 70.2 126.4 54.2 104.4 36.2 102.4 C 14.2 100.4 -1.8 82.4 0.2 58.4 C 2.2 34.4 10.2 18.4 32.2 6.4 Z'],
      null, [68.8, 67.2, 1.3, 'text/primary']],
    hexagon: [['bg/peach-soft', 17.6, 12, 'M 48.5 4 C 57.7 -1.3 67 -1.3 76.2 4 L 110.8 24 C 120.1 29.3 124.7 37.3 124.7 48 L 124.7 88 C 124.7 98.7 120.1 106.7 110.8 112 L 76.2 132 C 67 137.3 57.7 137.3 48.5 132 L 13.9 112 C 4.6 106.7 0 98.7 0 88 L 0 48 C 0 37.3 4.6 29.3 13.9 24 L 48.5 4 Z'],
      null, [66.8, 79.2, 1.3, 'text/primary']],
    burst: [['border/accent', 11.8, 8.5, 'M 63.4 2.5 C 66.6 -0.8 69.8 -0.8 73 2.5 L 81.3 11.2 C 84.5 14.6 88.4 15.9 93 15 L 104.8 12.9 C 109.4 12 112 13.9 112.6 18.5 L 114.2 30.4 C 114.8 35.1 117.2 38.4 121.4 40.4 L 132.3 45.6 C 136.5 47.6 137.5 50.6 135.2 54.8 L 129.5 65.3 C 127.3 69.4 127.3 73.5 129.5 77.6 L 135.2 88.2 C 137.5 92.3 136.5 95.3 132.3 97.4 L 121.4 102.5 C 117.2 104.5 114.8 107.9 114.2 112.5 L 112.6 124.4 C 112 129 109.4 130.9 104.8 130.1 L 93 127.9 C 88.4 127 84.5 128.3 81.3 131.7 L 73 140.4 C 69.8 143.8 66.6 143.8 63.4 140.4 L 55.1 131.7 C 51.9 128.3 48 127 43.4 127.9 L 31.6 130.1 C 27 130.9 24.4 129 23.8 124.4 L 22.2 112.5 C 21.6 107.9 19.2 104.5 15 102.5 L 4.1 97.4 C -0.1 95.3 -1.1 92.3 1.1 88.2 L 6.9 77.6 C 9.1 73.5 9.1 69.4 6.9 65.3 L 1.1 54.8 C -1.1 50.6 -0.1 47.6 4.1 45.6 L 15 40.4 C 19.2 38.4 21.6 35.1 22.2 30.4 L 23.8 18.5 C 24.4 13.9 27 12 31.6 12.9 L 43.4 15 C 48 15.9 51.9 14.6 55.1 11.2 L 63.4 2.5 Z'],
      null, [66.8, 77.2, 1.3, 'text/primary']],
    pear: [['border/brand', 28.2, 10, 'M 51.8 0 C 63.8 0 69.8 12 69.8 28 C 69.8 46 83.8 56 95.8 74 C 111.8 98 105.8 138 51.8 140 C -2.2 138 -8.2 98 7.8 74 C 19.8 56 33.8 46 33.8 28 C 33.8 12 39.8 0 51.8 0 Z'],
      null, [64.8, 97.2, 1.3, 'text/primary']],
    apple: [['bg/peach-soft', 18.6, 32.7, 'M 61.4 9.3 C 73.4 -2.7 99.4 -4.7 113.4 13.3 C 129.4 35.3 123.4 73.3 107.4 95.3 C 95.4 111.3 81.4 117.3 71.4 113.3 C 65.4 110.3 57.4 110.3 51.4 113.3 C 41.4 117.3 27.4 111.3 15.4 95.3 C -0.6 73.3 -6.6 35.3 9.4 13.3 C 23.4 -4.7 49.4 -2.7 61.4 9.3 Z'],
      ['border/brand', 82, 12, 'M 0 26 C 2 10 14 0 32 0 C 30 14 20 24 0 26 Z'], [66.8, 81.2, 1.3, 'text/primary']],
    flame: [['border/accent', 30.4, 6, 'M 49.6 0 C 57.6 24 89.6 44 97.6 80 C 105.6 116 81.6 144 49.6 144 C 17.6 144 -6.4 116 1.6 82 C 5.6 64 17.6 54 25.6 44 C 27.6 58 31.6 66 39.6 70 C 35.6 44 39.6 20 49.6 0 Z'],
      null, [62.8, 97.2, 1.3, 'text/primary']],
    wobble: [['border/brand', 0, 0, null],
      null, [66.8, 77.2, 1.3, 'text/primary']],
    mound: [['bg/peach-soft', 8, 46, 'M 0 82 C 0 34 32 0 72 0 C 112 0 144 34 144 82 C 144 88.7 140.7 92 134 92 L 10 92 C 3.3 92 0 88.7 0 82 Z'],
      null, [68.8, 85.2, 1.3, 'text/primary']],
    acorn: [['border/accent', 37.8, 64, 'M 0.2 0 L 84.2 0 C 86.2 44 68.2 76 42.2 88 C 16.2 76 -1.8 44 0.2 0 Z'],
      ['border/brand', 26, 6, 'M 0 54 C 0 28 24 16 54 16 C 84 16 108 28 108 54 C 108 60.7 104.7 64 98 64 L 10 64 C 3.3 64 0 60.7 0 54 Z M 50 2 C 52.7 -0.7 55.3 -0.7 58 2 L 58 18 L 50 18 L 50 2 Z'], [54.8, 87.2, 1.3, 'text/primary']],
    leaf: [['border/brand', 18, 18, 'M 0 124 C 0 54 40 4 124 0 C 124 82 82 124 0 124 Z'],
      null, [54.8, 77.2, 1.3, 'text/primary']],
    donut: [['bg/peach-soft', 14, 14, 'M 132 66 C 132 83.5 125 100.3 112.7 112.7 C 100.3 125 83.5 132 66 132 C 48.5 132 31.7 125 19.3 112.7 C 7 100.3 0 83.5 0 66 C 0 48.5 7 31.7 19.3 19.3 C 31.7 7 48.5 0 66 0 C 83.5 0 100.3 7 112.7 19.3 C 125 31.7 132 48.5 132 66 Z M 88 66 C 88 71.8 85.7 77.4 81.6 81.6 C 77.4 85.7 71.8 88 66 88 C 60.2 88 54.6 85.7 50.4 81.6 C 46.3 77.4 44 71.8 44 66 C 44 60.2 46.3 54.6 50.4 50.4 C 54.6 46.3 60.2 44 66 44 C 71.8 44 77.4 46.3 81.6 50.4 C 85.7 54.6 88 60.2 88 66 Z'],
      null, [86, 94, 1, 'text/primary']],
    bun: [['border/accent', 14, 40, 'M 0 68 C 0 24 30 0 66 0 C 102 0 132 24 132 68 C 132 84 120 90 106 90 L 26 90 C 12 90 0 84 0 68 Z'],
      ['border/brand', 56.2, 51.2, 'M 1.8 8.8 C 4.8 6.8 9.8 8.8 9.8 11.8 C 9.8 14.8 5.8 15.8 2.8 14.8 C -0.2 13.8 -1.2 10.8 1.8 8.8 Z M 27.8 0.8 C 30.8 -1.2 35.8 0.8 35.8 3.8 C 35.8 6.8 31.8 7.8 28.8 6.8 C 25.8 5.8 24.8 2.8 27.8 0.8 Z M 47.8 12.8 C 50.8 10.8 55.8 12.8 55.8 15.8 C 55.8 18.8 51.8 19.8 48.8 18.8 C 45.8 17.8 44.8 14.8 47.8 12.8 Z'], [68.8, 79.2, 1.3, 'text/primary']],
    tree: [['border/brand', 24, 8, 'M 112 56 C 112 63.4 110.6 70.6 107.7 77.4 C 104.9 84.2 100.8 90.4 95.6 95.6 C 90.4 100.8 84.2 104.9 77.4 107.7 C 70.6 110.6 63.4 112 56 112 C 48.6 112 41.4 110.6 34.6 107.7 C 27.8 104.9 21.6 100.8 16.4 95.6 C 11.2 90.4 7.1 84.2 4.3 77.4 C 1.4 70.6 0 63.4 0 56 C 0 48.6 1.4 41.4 4.3 34.6 C 7.1 27.8 11.2 21.6 16.4 16.4 C 21.6 11.2 27.8 7.1 34.6 4.3 C 41.4 1.4 48.6 0 56 0 C 63.4 0 70.6 1.4 77.4 4.3 C 84.2 7.1 90.4 11.2 95.6 16.4 C 100.8 21.6 104.9 27.8 107.7 34.6 C 110.6 41.4 112 48.6 112 56 Z'],
      ['bg/peach-soft', 70, 119, 'M 0 0 L 20 0 L 20 27 C 20 31 18 33 14 33 L 6 33 C 2 33 0 31 0 27 L 0 0 Z'], [64.8, 57.2, 1.3, 'text/primary']],
    'round-leaf': [['bg/peach-soft', 34.8, 10, 'M 45.2 0 C 87.2 22 103.2 70 79.2 110 C 67.2 128 55.2 134 45.2 134 C 35.2 134 23.2 128 11.2 110 C -12.8 70 3.2 22 45.2 0 Z'],
      ['border/brand', 76, 140, 'M 0 0 L 8 0 L 8 14 C 8 16.7 6.7 18 4 18 C 1.3 18 0 16.7 0 14 L 0 0 Z'], [62.8, 79.2, 1.3, 'text/primary']],
    dog: [['border/accent', 38, 22, 'M 6 18 C 6 6 18 0 42 0 C 66 0 78 6 78 18 L 84 82 C 84 110 66 124 42 124 C 18 124 0 110 0 82 L 6 18 Z'],
      ['border/brand', 13.8, 29.8, 'M 32.2 0.2 C 14.2 -1.8 -1.8 14.2 0.2 42.2 C 2.2 60.2 14.2 68.2 24.2 64.2 C 30.2 50.2 34.2 26.2 32.2 0.2 Z M 100.2 0.2 C 118.2 -1.8 134.2 14.2 132.2 42.2 C 130.2 60.2 118.2 68.2 108.2 64.2 C 102.2 50.2 98.2 26.2 100.2 0.2 Z'], [66.8, 95.2, 1.3, 'text/primary']],
    gumdrop: [['border/brand', 20, 16, 'M 60 0 C 80 0 92 24 106 58 C 120 92 126 112 112 124 C 100 134 80 132 60 132 C 40 132 20 134 8 124 C -6 112 0 92 14 58 C 28 24 40 0 60 0 Z'],
      null, [64.8, 91.2, 1.3, 'text/primary']],
    sparkle: [['bg/peach-soft', 8, 8, 'M 72 0 C 86.7 33.3 110.7 57.3 144 72 C 110.7 86.7 86.7 110.7 72 144 C 57.3 110.7 33.3 86.7 0 72 C 33.3 57.3 57.3 33.3 72 0 Z'],
      null, [66, 78, 1, 'text/primary']],
    pickle: [['border/accent', 42.7, 8.6, 'M 74.1 35.2 C 77 18.9 66.1 3.3 49.8 0.5 C 33.5 -2.4 17.9 8.5 15 24.8 L 0.5 107.5 C -2.4 123.8 8.5 139.4 24.8 142.3 C 41.1 145.1 56.7 134.3 59.5 117.9 L 74.1 35.2 Z'],
      null, [62, 96, 1, 'text/primary']],
    coil: [['border/brand', 21, 13.5, 'M 59 0 C 71.2 0 83.8 1.2 93.9 3.8 C 98.8 5.1 104 6.9 108.3 9.8 C 112.4 12.6 118 18 118 26.5 C 118 34.6 113.2 40.2 109 43.4 C 104.9 46.6 99.8 48.9 95.1 50.6 C 85.4 54.1 73 56.8 61.8 59.2 C 50.5 61.7 40.3 63.9 32.8 66.5 C 40.3 69.1 50.5 71.3 61.8 73.8 C 73 76.2 85.4 78.9 95.1 82.4 C 99.8 84.1 104.9 86.4 109 89.6 C 113.2 92.8 118 98.4 118 106.5 C 118 114.6 113.2 120.2 108.8 123.5 C 104.5 126.7 99.3 128.8 94.3 130.3 C 84.1 133.2 71.3 134.6 59.1 134.7 C 46.9 134.9 34.2 133.8 24.1 131.2 C 19.2 129.9 14 128.1 9.7 125.2 C 5.6 122.4 0 117 0 108.5 C 0 101.3 5.8 95.5 13 95.5 C 18.7 95.5 23.5 99.1 25.3 104.2 C 26.3 104.7 28.1 105.4 30.6 106 C 37.8 107.8 48.1 108.9 58.9 108.8 C 68.2 108.6 77.2 107.7 84 106.1 C 76.6 103.7 66.9 101.5 56.2 99.2 C 45 96.8 32.6 94.1 22.9 90.6 C 18.2 88.9 13.1 86.6 9 83.4 C 4.8 80.2 0 74.6 0 66.5 C 0 58.4 4.8 52.8 9 49.6 C 13.1 46.4 18.2 44.1 22.9 42.4 C 32.6 38.9 45 36.2 56.2 33.8 C 65.8 31.7 74.4 29.8 81.5 27.7 C 75 26.6 67.2 26 59 26 C 48.2 26 37.8 27.1 30.7 29 C 28.1 29.6 26.4 30.3 25.3 30.8 C 23.5 35.9 18.7 39.5 13 39.5 C 5.8 39.5 0 33.7 0 26.5 C 0 18 5.6 12.6 9.7 9.8 C 14 6.9 19.2 5.1 24.1 3.8 C 34.2 1.2 46.8 0 59 0 Z'],
      null, [66.7, 122.5, 0.72, 'text/primary']],
    crystal: [['bg/peach-soft', 16.9, 13.3, 'M 36.2 5.9 C 40.8 1.1 46.4 -0.8 53 0.3 L 83.3 5.1 C 89.8 6.2 95.1 9.4 98.9 14.9 L 121.3 46.5 C 125.2 52 126.2 57.9 124.5 64.3 L 113.8 103.1 C 112 109.5 108.1 114 101.9 116.6 L 64.3 132.8 C 58.2 135.4 52.3 134.9 46.7 131.3 L 13.5 110.1 C 7.9 106.5 4.8 101.4 4.1 94.8 L 0.1 54.7 C -0.5 48 1.4 42.3 6 37.5 L 36.2 5.9 Z'],
      ['border/brand', 24.6, 20.8, 'M 35.7 5 C 36.8 1.1 39.3 -0.5 43.3 0.1 L 75.4 5.3 C 79.4 5.9 80.8 8.1 79.6 11.9 L 73.1 33.5 C 71.9 37.3 69.4 38.9 65.4 38.4 L 33.3 34 C 29.3 33.5 27.9 31.3 29.1 27.4 L 35.7 5 Z M 0.1 47.2 C -0.4 43.2 1.4 41 5.3 40.7 L 15.4 39.7 C 19.4 39.4 21.6 41.2 22.1 45.1 L 26.6 81.2 C 27.1 85.2 25.4 87.5 21.5 88.3 L 11.3 90.1 C 7.3 90.8 5.1 89.2 4.7 85.2 L 0.1 47.2 Z'], [62.8, 83.2, 1.3, 'text/primary']],
    squircle: [['border/accent', 18.1, 18.1, 'M 103.7 21.4 L 76 5.4 C 56.9 -5.7 32.4 0.9 21.4 20 L 5.4 47.7 C -5.7 66.8 0.9 91.3 20 102.4 L 47.7 118.4 C 66.8 129.4 91.3 122.8 102.4 103.7 L 118.4 76 C 129.4 56.9 122.8 32.4 103.7 21.4 Z'],
      null, [67.2, 80.8, 1.2, 'text/primary']],
    onion: [['border/brand', 14, 10, 'M 66 0 C 74 0 82 10 94 26 L 114 52 C 126 68 132 82 132 96 C 132 124 102 142 66 142 C 30 142 0 124 0 96 C 0 82 6 68 18 52 L 38 26 C 50 10 58 0 66 0 Z'],
      null, [62.8, 91.2, 1.3, 'text/primary']],
    dome: [['bg/peach-soft', 21.6, 36, 'M 0.4 96 C -3.6 40 22.4 0 60.4 0 C 98.4 0 122.4 40 118.4 92 C 118.4 98 115.4 101 109.4 101 L 7.4 104 C 3.4 104 0.4 101 0.4 96 Z'],
      null, [64.8, 83.2, 1.3, 'text/primary']],
    clover: [['border/accent', 20, 22, 'M 88 0 C 105.7 0 120 14.3 120 32 C 120 43.3 114.1 53.3 105.2 59 C 114.1 64.7 120 74.7 120 86 C 120 103.7 105.7 118 88 118 C 76 118 65.5 111.3 60 101.5 C 54.5 111.3 44 118 32 118 C 14.3 118 0 103.7 0 86 C 0 74.7 5.9 64.7 14.8 59 C 5.9 53.3 0 43.3 0 32 C 0 14.3 14.3 0 32 0 C 44 0 54.5 6.7 60 16.5 C 65.5 6.7 76 0 88 0 Z'],
      null, [61.2, 72.8, 1.2, 'text/primary']],
    cylinder: [['border/brand', 28, 24.5, 'M 0 13.5 C 0 -4.5 104 -4.5 104 13.5 L 100 99.5 C 100 119.5 4 119.5 4 99.5 L 0 13.5 Z'],
      null, [60.8, 75.2, 1.3, 'text/primary']],
    oval: [['bg/peach-soft', 10.3, 21.6, 'M 79.8 115.6 C 117.9 108.8 144.2 77.8 138.6 46.2 C 133.1 14.7 97.7 -5.4 59.6 1.3 C 21.5 8 -4.8 39.1 0.7 70.6 C 6.3 102.2 41.7 122.3 79.8 115.6 Z'],
      null, [66.8, 77.2, 1.3, 'text/primary']],
  };

  // Wobble is generated (same formula as the Figma vector) to keep this file small.
  (function () {
    let d = ''; for (let i = 0; i <= 180; i++) { const a = i / 180 * 2 * Math.PI, r = 64 + 5 * Math.sin(8 * a); d += (i ? 'L ' : 'M ') + (80 + r * Math.cos(a)).toFixed(1) + ' ' + (80 + r * Math.sin(a)).toFixed(1) + ' '; }
    S.wobble[0][3] = d + 'Z';
  })();

  // Shift every coordinate pair of an absolute path (M/L/C/Q/Z only) by dx, dy.
  function shift(d, dx, dy) {
    if (!dx && !dy) return d;
    let i = 0;
    return d.replace(/-?\d*\.?\d+(?:e-?\d+)?/g, (n) => ((i++ % 2 ? +n + dy : +n + dx)).toFixed(2));
  }
  // Shapes with holes (donut) morph their outer ring; the hole is added when the morph lands.
  const firstRing = (d) => { const i = d.indexOf('Z'); return i > 0 && d.slice(i + 1).trim() ? d.slice(0, i + 1) : d; };
  const SHAPES = {};
  for (const [name, [b, det, m]] of Object.entries(S)) {
    const bd = shift(b[3], b[1], b[2]);
    SHAPES[name] = {
      body: { token: b[0], d: bd, outer: firstRing(bd) },
      detail: det ? { token: det[0], d: shift(det[3], det[1], det[2]) } : null,
      mouth: { x: m[0], y: m[1], s: m[2], token: m[3] },
    };
  }
  const MOUTH_D = {};
  for (const [name, [x, y, d, hole]] of Object.entries(MOUTHS)) MOUTH_D[name] = { outer: shift(d, x, y), full: hole ? shift(d + ' ' + hole, x, y) : shift(d, x, y) };

  const MOODS = {
    idle: { expression: 'smile', motion: 'breathe' },
    happy: { expression: 'laugh', motion: 'bounce' },
    thinking: { expression: 'calm', motion: 'tilt' },
    surprised: { expression: 'wow', motion: 'pop' },
    curious: { expression: 'oh', motion: 'tilt' },
    proud: { expression: 'smirk', motion: 'breathe' },
    sorry: { expression: 'sad', motion: 'sink' },
  };

  const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const reduced = () => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const NS = 'http://www.w3.org/2000/svg';

  const STYLE = `
    :host{display:inline-block;width:var(--size,160px);height:var(--size,160px);line-height:0}
    svg{width:100%;height:100%;overflow:visible}
    path{transition:fill .5s ease, opacity .4s ease}
    .detail{transition:fill .5s ease, opacity .4s ease}
    .mouth{transition:transform .55s cubic-bezier(.65,0,.35,1)}
    .rig{transform-origin:80px 150px;transform-box:view-box}
    :host([motion="breathe"]) .rig{animation:breathe 3.2s ease-in-out infinite}
    :host([motion="bounce"]) .rig{animation:bounce .9s cubic-bezier(.3,0,.3,1) infinite}
    :host([motion="tilt"]) .rig{animation:tilt 2.6s ease-in-out infinite}
    :host([motion="pop"]) .rig{animation:pop .6s cubic-bezier(.2,1.6,.4,1) 1}
    :host([motion="sink"]) .rig{animation:sink 2.4s ease-in-out infinite}
    @keyframes breathe{0%,100%{transform:scale(1,1)}50%{transform:scale(1.025,.975)}}
    @keyframes bounce{0%,100%{transform:translateY(0) scale(1,1)}30%{transform:translateY(-14px) scale(.97,1.04)}55%{transform:translateY(0) scale(1.05,.94)}75%{transform:translateY(-3px) scale(1,1)}}
    @keyframes tilt{0%,100%{transform:rotate(0)}35%{transform:rotate(-5deg)}70%{transform:rotate(3deg)}}
    @keyframes pop{0%{transform:scale(.86)}100%{transform:scale(1)}}
    @keyframes sink{0%,100%{transform:translateY(0) scale(1,1)}50%{transform:translateY(4px) scale(1.03,.96)}}
    :host([motion]) .rig{animation-delay:var(--delay,0s)}
    @media (prefers-reduced-motion:reduce){.rig{animation:none!important}.mouth{transition:none}}
  `;

  class LojoMascot extends HTMLElement {
    static get observedAttributes() { return ['shape', 'expression', 'size', 'mood']; }
    constructor() {
      super();
      const root = this.attachShadow({ mode: 'open' });
      root.innerHTML = `<style>${STYLE}</style>`;
      const svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('viewBox', '0 0 160 160');
      svg.setAttribute('role', 'img');
      this._rig = document.createElementNS(NS, 'g'); this._rig.setAttribute('class', 'rig');
      this._body = document.createElementNS(NS, 'path'); this._body.setAttribute('fill-rule', 'evenodd');
      this._detail = document.createElementNS(NS, 'path'); this._detail.setAttribute('class', 'detail'); this._detail.setAttribute('fill-rule', 'evenodd');
      this._mouthG = document.createElementNS(NS, 'g'); this._mouthG.setAttribute('class', 'mouth');
      this._mouth = document.createElementNS(NS, 'path'); this._mouth.setAttribute('fill-rule', 'evenodd');
      this._mouthG.appendChild(this._mouth);
      this._rig.append(this._body, this._detail, this._mouthG);
      svg.appendChild(this._rig); root.appendChild(svg);
      this._svg = svg;
      this._state = { shape: null, expression: null };
      this._anims = {};
    }
    connectedCallback() { this._render(true); }
    attributeChangedCallback(name, oldV, newV) {
      if (name === 'size') { this.style.setProperty('--size', (parseFloat(newV) || 160) + 'px'); return; }
      if (name === 'mood') { if (newV) this.mood(newV); return; }
      if (this.isConnected) this._render(oldV === null && !this._state.shape);
    }
    get shape() { return this.getAttribute('shape') || 'cloud'; }
    set shape(v) { this.setAttribute('shape', v); }
    get expression() { return this.getAttribute('expression') || 'smile'; }
    set expression(v) { this.setAttribute('expression', v); }
    mood(name) {
      const m = MOODS[name]; if (!m) return;
      this.expression = m.expression;
      this.setAttribute('motion', '');
      requestAnimationFrame(() => this.setAttribute('motion', m.motion));
    }
    static get shapes() { return Object.keys(SHAPES); }
    static get expressions() { return Object.keys(MOUTHS); }
    static get moods() { return Object.keys(MOODS); }

    _morph(key, el, fromD, toD, ms, finalD) {
      if (this._anims[key]) cancelAnimationFrame(this._anims[key]);
      if (!fromD || reduced() || !window.flubber || fromD === toD) { el.setAttribute('d', finalD || toD); return; }
      const interp = window.flubber.interpolate(fromD, toD, { maxSegmentLength: 3 });
      const t0 = performance.now();
      const step = (now) => {
        const t = Math.min(1, (now - t0) / ms);
        el.setAttribute('d', t < 1 ? interp(ease(t)) : (finalD || toD));
        if (t < 1) this._anims[key] = requestAnimationFrame(step);
      };
      this._anims[key] = requestAnimationFrame(step);
    }

    _render(instant) {
      const sh = SHAPES[this.shape] || SHAPES.cloud;
      const ex = MOUTH_D[this.expression] || MOUTH_D.smile;
      const prev = this._state;
      const ms = instant ? 0 : 650;
      this._svg.setAttribute('aria-label', `lojo ${this.shape} mascot, ${this.expression} expression`);

      if (prev.shape !== this.shape) {
        const p = prev.shape && SHAPES[prev.shape];
        this._morph('body', this._body, p && p.body.outer, sh.body.outer, ms, sh.body.d);
        this._body.style.fill = cssVar(sh.body.token);
        if (sh.detail) { this._detail.setAttribute('d', sh.detail.d); this._detail.style.fill = cssVar(sh.detail.token); }
        this._detail.style.opacity = sh.detail ? 1 : 0;
        this._mouthG.style.transform = `translate(${sh.mouth.x}px, ${sh.mouth.y}px) scale(${sh.mouth.s})`;
        this._mouth.style.fill = cssVar(sh.mouth.token);
      }
      if (prev.expression !== this.expression) {
        const p = prev.expression && MOUTH_D[prev.expression];
        this._morph('mouth', this._mouth, p && p.outer, ex.outer, instant ? 0 : 420, ex.full);
      }
      this._state = { shape: this.shape, expression: this.expression };
    }
  }

  if (!customElements.get('lojo-mascot')) customElements.define('lojo-mascot', LojoMascot);
  window.LojoMascot = LojoMascot;
})();

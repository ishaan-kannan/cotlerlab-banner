/* Icons for the Quantum Learning, Sensing, and Algorithms page.
   Each icon is SVG markup for a 120 x 120 box. "currentColor" is the ink colour;
   elements with class "acc" use the accent colour (set with CSS: .acc { stroke/fill }). */
window.QLSA_ICONS = {
  /* Quantum sensing: a signal wave arriving at a Bloch-sphere sensor */
  sensing:
    '<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' +
      '<path class="acc" d="M6 60 C 10 48, 14 48, 18 60 S 26 72, 30 60 S 38 48, 42 60" stroke-width="2.6"/>' +
      '<circle cx="76" cy="60" r="34"/>' +
      '<ellipse cx="76" cy="60" rx="34" ry="9.5" opacity=".55"/>' +
      '<path d="M76 26 V94" opacity=".35" stroke-dasharray="3 4"/>' +
      '<path class="acc" d="M76 60 L96 36" stroke-width="2.8"/>' +
      '<path class="acc" d="M86 40 C 92 44, 99 44, 104 40" opacity=".55" stroke-dasharray="2.5 3.5"/>' +
    '</g>' +
    '<circle cx="76" cy="60" r="3" fill="currentColor"/>' +
    '<circle class="acc-fill" cx="96" cy="36" r="4.6"/>',

  /* Learning theory: noisy data with a fitted model and its confidence band */
  learning:
    '<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' +
      '<path d="M16 16 V100 H106" opacity=".7"/>' +
      '<path class="acc" d="M20 92 C 40 88, 52 70, 64 56 S 86 30, 104 26" stroke-width="2.8"/>' +
      '<path class="acc" d="M20 82 C 40 78, 52 60, 64 46 S 86 20, 104 16" opacity=".25"/>' +
      '<path class="acc" d="M20 100 C 40 97, 52 80, 64 66 S 86 40, 104 36" opacity=".25"/>' +
    '</g>' +
    '<g fill="currentColor">' +
      '<circle cx="26" cy="86" r="3.2"/><circle cx="36" cy="92" r="3.2"/><circle cx="44" cy="78" r="3.2"/>' +
      '<circle cx="54" cy="74" r="3.2"/><circle cx="60" cy="52" r="3.2"/><circle cx="70" cy="58" r="3.2"/>' +
      '<circle cx="78" cy="40" r="3.2"/><circle cx="88" cy="38" r="3.2"/><circle cx="98" cy="22" r="3.2"/>' +
    '</g>',

  /* Quantum algorithms: a short circuit ending in measurements */
  algorithms:
    '<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">' +
      '<path d="M10 34 H92 M10 60 H92 M10 86 H92" opacity=".55"/>' +
      '<rect x="22" y="24" width="20" height="20" rx="3" fill="#fff"/>' +
      '<rect x="22" y="76" width="20" height="20" rx="3" fill="#fff"/>' +
      '<path d="M56 34 V67"/>' +
      '<circle cx="56" cy="60" r="7" fill="#fff"/><path d="M56 53 V67 M49 60 H63"/>' +
      '<path d="M76 60 V93"/>' +
      '<circle cx="76" cy="86" r="7" fill="#fff"/><path d="M76 79 V93 M69 86 H83"/>' +
    '</g>' +
    '<g font-family="Inter Variable, Inter, Helvetica Neue, Arial, sans-serif" font-size="13" font-weight="600" text-anchor="middle" fill="currentColor">' +
      '<text x="32" y="39">H</text><text x="32" y="91">H</text>' +
    '</g>' +
    '<circle cx="56" cy="34" r="3.6" fill="currentColor"/><circle cx="76" cy="60" r="3.6" fill="currentColor"/>' +
    '<g class="acc" fill="#fff" stroke-width="2.2" stroke-linecap="round">' +
      '<rect x="92" y="25" width="20" height="18" rx="3"/><path d="M95 39 A 7 7 0 0 1 109 39" fill="none"/><path d="M102 39 L108 29" fill="none"/>' +
      '<rect x="92" y="51" width="20" height="18" rx="3"/><path d="M95 65 A 7 7 0 0 1 109 65" fill="none"/><path d="M102 65 L108 55" fill="none"/>' +
      '<rect x="92" y="77" width="20" height="18" rx="3"/><path d="M95 91 A 7 7 0 0 1 109 91" fill="none"/><path d="M102 91 L108 81" fill="none"/>' +
    '</g>'
};

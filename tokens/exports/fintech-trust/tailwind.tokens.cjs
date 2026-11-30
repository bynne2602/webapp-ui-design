// SINH TỰ ĐỘNG bởi `uid tokens export --to tailwind` — đừng sửa tay.
// Dùng cùng tokens.css (biến CSS). Tailwind v3: module.exports = { theme: { extend: require('./tailwind.tokens.cjs') } }
// Tailwind v4: xem tailwind.theme.css.
module.exports = {
  "colors": {
    "bg": {
      "default": "var(--color-bg-default)",
      "subtle": "var(--color-bg-subtle)",
      "inverse": "var(--color-bg-inverse)"
    },
    "surface": {
      "default": "var(--color-surface-default)",
      "raised": "var(--color-surface-raised)",
      "sunken": "var(--color-surface-sunken)",
      "overlay": "var(--color-surface-overlay)"
    },
    "text": {
      "default": "var(--color-text-default)",
      "muted": "var(--color-text-muted)",
      "subtle": "var(--color-text-subtle)",
      "link": "var(--color-text-link)",
      "inverse": "var(--color-text-inverse)"
    },
    "border": {
      "subtle": "var(--color-border-subtle)",
      "default": "var(--color-border-default)",
      "strong": "var(--color-border-strong)"
    },
    "action": {
      "primary": "var(--color-action-primary)",
      "primary-hover": "var(--color-action-primary-hover)",
      "on-primary": "var(--color-action-on-primary)",
      "secondary": "var(--color-action-secondary)",
      "on-secondary": "var(--color-action-on-secondary)",
      "danger": "var(--color-action-danger)",
      "on-danger": "var(--color-action-on-danger)"
    },
    "status": {
      "success": "var(--color-status-success)",
      "success-bg": "var(--color-status-success-bg)",
      "success-text": "var(--color-status-success-text)",
      "warning": "var(--color-status-warning)",
      "warning-bg": "var(--color-status-warning-bg)",
      "warning-text": "var(--color-status-warning-text)",
      "danger": "var(--color-status-danger)",
      "danger-bg": "var(--color-status-danger-bg)",
      "danger-text": "var(--color-status-danger-text)",
      "info": "var(--color-status-info)",
      "info-bg": "var(--color-status-info-bg)",
      "info-text": "var(--color-status-info-text)"
    },
    "focus": {
      "ring": "var(--color-focus-ring)"
    },
    "overlay": {
      "scrim": "var(--color-overlay-scrim)"
    },
    "data": {
      "1": "var(--color-data-1)",
      "2": "var(--color-data-2)",
      "3": "var(--color-data-3)",
      "4": "var(--color-data-4)",
      "5": "var(--color-data-5)",
      "6": "var(--color-data-6)"
    },
    "finance": {
      "gain": "var(--color-finance-gain)",
      "loss": "var(--color-finance-loss)",
      "reference": "var(--color-finance-reference)",
      "ceiling": "var(--color-finance-ceiling)",
      "floor": "var(--color-finance-floor)"
    }
  },
  "spacing": {
    "px": "var(--space-px)",
    "0": "var(--space-0)",
    "1": "var(--space-1)",
    "2": "var(--space-2)",
    "3": "var(--space-3)",
    "4": "var(--space-4)",
    "5": "var(--space-5)",
    "6": "var(--space-6)",
    "8": "var(--space-8)",
    "10": "var(--space-10)",
    "12": "var(--space-12)",
    "16": "var(--space-16)",
    "20": "var(--space-20)",
    "24": "var(--space-24)",
    "32": "var(--space-32)",
    "section": "var(--space-section)",
    "gutter": "var(--space-gutter)"
  },
  "borderRadius": {
    "none": "var(--radius-none)",
    "xs": "var(--radius-xs)",
    "sm": "var(--radius-sm)",
    "md": "var(--radius-md)",
    "lg": "var(--radius-lg)",
    "xl": "var(--radius-xl)",
    "2xl": "var(--radius-2xl)",
    "pill": "var(--radius-pill)"
  },
  "fontFamily": {
    "sans": [
      "var(--font-family-sans)"
    ],
    "display": [
      "var(--font-family-display)"
    ],
    "serif": [
      "var(--font-family-serif)"
    ],
    "mono": [
      "var(--font-family-mono)"
    ]
  },
  "fontSize": {
    "xs": "var(--font-size-xs)",
    "sm": "var(--font-size-sm)",
    "md": "var(--font-size-md)",
    "lg": "var(--font-size-lg)",
    "xl": "var(--font-size-xl)",
    "2xl": "var(--font-size-2xl)",
    "3xl": "var(--font-size-3xl)",
    "4xl": "var(--font-size-4xl)",
    "5xl": "var(--font-size-5xl)",
    "6xl": "var(--font-size-6xl)",
    "7xl": "var(--font-size-7xl)",
    "display": "var(--font-size-display)"
  },
  "fontWeight": {
    "regular": "var(--font-weight-regular)",
    "medium": "var(--font-weight-medium)",
    "semibold": "var(--font-weight-semibold)",
    "bold": "var(--font-weight-bold)"
  },
  "boxShadow": {
    "1": "var(--shadow-1)",
    "2": "var(--shadow-2)",
    "3": "var(--shadow-3)",
    "4": "var(--shadow-4)"
  },
  "transitionDuration": {
    "instant": "var(--motion-duration-instant)",
    "fast": "var(--motion-duration-fast)",
    "base": "var(--motion-duration-base)",
    "moderate": "var(--motion-duration-moderate)",
    "slow": "var(--motion-duration-slow)",
    "slower": "var(--motion-duration-slower)",
    "reveal": "var(--motion-duration-reveal)"
  },
  "transitionTimingFunction": {
    "standard": "var(--motion-easing-standard)",
    "decelerate": "var(--motion-easing-decelerate)",
    "accelerate": "var(--motion-easing-accelerate)",
    "emphasized-decelerate": "var(--motion-easing-emphasized-decelerate)",
    "emphasized-accelerate": "var(--motion-easing-emphasized-accelerate)",
    "expo-out": "var(--motion-easing-expo-out)",
    "back-out": "var(--motion-easing-back-out)",
    "linear": "var(--motion-easing-linear)"
  }
};

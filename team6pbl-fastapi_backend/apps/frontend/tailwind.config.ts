import type { Config } from 'tailwindcss';

export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        ink: '#17201b',
        field: '#f6f7f3',
        estate: '#1f7a5a',
        value: '#c5802b',
      },
    },
  },
} satisfies Config;

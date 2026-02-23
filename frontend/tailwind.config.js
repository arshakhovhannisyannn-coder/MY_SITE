/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Primary blue from Figma
        primary: {
          50: '#eff6ff',
          100: '#dbeafe',
          200: '#bfdbfe',
          300: '#93c5fd',
          400: '#60a5fa',
          500: '#3b82f6',
          600: '#2563eb',
          700: '#1d4ed8',
          800: '#1e40af',
          900: '#1e3a8a',
        },
        // Category icon colors from Figma
        category: {
          dj: '#dbeafe',        // Light blue
          photo: '#fce7f3',     // Light pink
          singer: '#fdf2f8',    // Pink
          music: '#dcfce7',     // Light green
          dancer: '#e0e7ff',    // Light purple
          car: '#cffafe',       // Light cyan
          designer: '#fef3c7',  // Light yellow
          host: '#fee2e2',      // Light coral
        },
        // Text colors
        text: {
          primary: '#1f2937',   // Dark gray for headings
          secondary: '#6b7280', // Gray for subtitles
          muted: '#9ca3af',     // Light gray
        },
        // Background colors
        background: {
          main: '#f8fafc',      // Light gray background
          card: '#ffffff',      // White cards
          hero: '#3b82f6',      // Blue hero gradient start
        },
        // Star rating color
        star: '#fbbf24',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'sans-serif'],
      },
      boxShadow: {
        'card': '0 1px 3px 0 rgb(0 0 0 / 0.1), 0 1px 2px -1px rgb(0 0 0 / 0.1)',
        'card-hover': '0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)',
        'search': '0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)',
      },
      borderRadius: {
        'xl': '0.75rem',
        '2xl': '1rem',
        '3xl': '1.5rem',
      },
    },
  },
  plugins: [
    require('@tailwindcss/forms'),
  ],
}

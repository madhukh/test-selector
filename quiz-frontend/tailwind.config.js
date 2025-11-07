/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'brand-navy': '#222f40',
        'brand-navy-dark': '#1a2430',
        'brand-navy-light': '#2d3f56',
        'brand-blue': '#3498db',
        'brand-blue-dark': '#2980b9',
        'brand-green': '#27ae60',
      },
      fontFamily: {
        'sans': ['Nunito', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        'xl': '12px',
        '2xl': '16px',
      }
    },
  },
  plugins: [],
}

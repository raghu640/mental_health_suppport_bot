/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        sage: {
          50: "#f6f9f6",
          100: "#e8f0e8",
          200: "#d1e2d1",
          300: "#a8c8a8",
          400: "#78a878",
          500: "#4f8a4f",
          600: "#3c6e3c",
          700: "#305730",
          800: "#274527",
          900: "#1f381f",
        },
      },
    },
  },
  plugins: [],
};

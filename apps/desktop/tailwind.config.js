/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        aura: {
          bg: "#0b0f17",
          panel: "#121826",
          accent: "#6d8bff",
          accent2: "#22d3ee",
        },
      },
    },
  },
  plugins: [],
};

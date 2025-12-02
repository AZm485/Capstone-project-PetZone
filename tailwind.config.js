/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',
    './products/templates/**/*.html',
    './cart/templates/**/*.html',

  ],
  theme: {
    extend: {
      colors: {
          Apricot: '#F7882F',
          Apple: '#DCC7AA',
          Blueberry: '#6B7A8F',
          Citrus: '#F7C331',
          Purple: '#9068be',
      },
    },
  },
  purge: {},
  plugins: [],
  
}


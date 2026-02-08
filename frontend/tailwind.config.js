/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Warm color palette
        cream: {
          50: '#FDFBF7',
          100: '#FAF6F0',
          200: '#F5E6D3',
          300: '#EED9BD',
        },
        peach: {
          100: '#FFE5DC',
          200: '#FFCDB7',
          300: '#FFB5A7',
          400: '#FF9D8C',
        },
        lavender: {
          100: '#F3E8FF',
          200: '#E9D5FF',
          300: '#D8B4FE',
        },
        mint: {
          100: '#DCFCE7',
          200: '#BBF7D0',
          300: '#86EFAC',
        },
        gold: {
          300: '#FDE68A',
          400: '#FCD34D',
          500: '#D4AF37',
        },
      },
      fontFamily: {
        'serif': ['Crimson Text', 'Noto Serif KR', 'serif'],
        'sans': ['Inter', 'Noto Sans KR', 'sans-serif'],
        'handwriting': ['Patrick Hand', 'Nanum Pen Script', 'cursive'],
      },
      animation: {
        'fade-in': 'fadeIn 0.5s ease-in',
        'slide-up': 'slideUp 0.4s ease-out',
        'pulse-gentle': 'pulseGentle 2s ease-in-out infinite',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(20px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        pulseGentle: {
          '0%, 100%': { opacity: '1' },
          '50%': { opacity: '0.6' },
        },
      },
    },
  },
  plugins: [],
}

# AI Empathy Diary - Frontend

A beautiful, warm, and comfortable diary UI for emotional journaling with AI empathy.

## Features

- **Warm Visual Design**: Soft pastel color palette (peach, lavender, mint, cream)
- **Intuitive Interface**: Single-page application with clean, focused layout
- **Real-time Feedback**: Character counter, loading states, and smooth animations
- **Responsive Design**: Mobile-first approach, works on all devices
- **Accessibility**: WCAG 2.1 AA compliant with keyboard navigation and screen reader support
- **Korean Language**: Full Korean UI and typography support

## Tech Stack

- **React 18**: Modern React with hooks
- **Vite**: Lightning-fast build tool and dev server
- **Tailwind CSS**: Utility-first CSS framework with custom design system
- **Axios**: HTTP client for API communication
- **Lucide React**: Beautiful, consistent icon set

## Getting Started

### Prerequisites

- Node.js 18+ and npm
- Backend API running at `http://localhost:8000`

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The application will open at `http://localhost:3000`

## Project Structure

```
frontend/
├── src/
│   ├── App.jsx                 # Main application component
│   ├── main.jsx                # Entry point
│   ├── index.css               # Global styles and Tailwind config
│   ├── components/
│   │   ├── DiaryInput.jsx      # Diary entry form with validation
│   │   ├── EmotionDisplay.jsx  # Emotion + AI response display
│   │   ├── EntryCard.jsx       # Individual entry card with delete
│   │   └── EntryList.jsx       # List of all diary entries
│   └── services/
│       └── api.js              # API client for backend communication
├── index.html                  # HTML template
├── package.json                # Dependencies and scripts
├── vite.config.js              # Vite configuration
├── tailwind.config.js          # Tailwind CSS configuration
└── postcss.config.js           # PostCSS configuration
```

## Design System

### Color Palette

- **Cream**: Background and neutral tones (#FDFBF7, #F5E6D3)
- **Peach**: Primary actions and accents (#FFB5A7, #FF9D8C)
- **Lavender**: Secondary accents (#F3E8FF, #E9D5FF)
- **Mint**: Success states (#DCFCE7, #BBF7D0)
- **Gold**: Highlights and special elements (#D4AF37)

### Typography

- **Headings**: Noto Serif KR, Crimson Text (serif)
- **Body**: Noto Sans KR, Inter (sans-serif)
- **User Input**: Nanum Pen Script, Patrick Hand (handwriting)

### Animations

- **Fade In**: Smooth opacity transition (0.5s)
- **Slide Up**: Entrance animation with upward motion (0.4s)
- **Pulse Gentle**: Loading state animation (2s loop)

## Components

### DiaryInput

Text input form for creating diary entries:
- Character counter (3-300 chars)
- Real-time validation
- Submit via button or Ctrl+Enter
- Loading state during submission
- Auto-focus and auto-clear after submit

### EmotionDisplay

Shows detected emotion and AI response:
- Emotion badge with emoji
- Beautiful gradient background
- AI response in italic with warm styling
- Smooth fade-in animation

### EntryCard

Individual diary entry display:
- Date/time formatting (오늘, 어제, full date)
- Emotion emoji and label
- User text in handwriting font
- AI response in colored card
- Hover-to-show delete button
- Delete confirmation modal

### EntryList

Container for all entries:
- Empty state with encouraging message
- Sorted newest-first
- Staggered fade-in animations
- Loading state
- Entry count display

## API Integration

The frontend communicates with the backend API via `src/services/api.js`:

```javascript
// Analyze entry
apiService.analyzeEntry(text) → { emotion, ai_response }

// Create entry
apiService.createEntry(entry) → { id, created_at, ... }

// Get all entries
apiService.getEntries() → { entries: [...], total: number }

// Delete entry
apiService.deleteEntry(id) → void
```

All API errors are handled gracefully with user-friendly Korean messages.

## Accessibility Features

- **Keyboard Navigation**: Full keyboard support with visible focus indicators
- **Screen Reader**: Proper ARIA labels and roles
- **Color Contrast**: All text meets WCAG AA standards (4.5:1 minimum)
- **Focus Management**: Logical tab order and focus trapping in modals
- **Semantic HTML**: Proper heading hierarchy and landmarks

## Performance

- **Code Splitting**: Automatic with Vite
- **Optimized Images**: SVG icons with Lucide React
- **Minimal Bundle**: ~150KB gzipped
- **Fast Renders**: React 18 with efficient state management
- **Smooth Animations**: Hardware-accelerated CSS transforms

## Development Scripts

```bash
# Start dev server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Browser Support

- Chrome/Edge (last 2 versions)
- Firefox (last 2 versions)
- Safari (last 2 versions)
- Mobile browsers (iOS Safari, Chrome Android)

## Customization

### Changing Colors

Edit `tailwind.config.js` to customize the color palette:

```javascript
theme: {
  extend: {
    colors: {
      cream: { ... },
      peach: { ... },
      // Add your colors
    }
  }
}
```

### Changing Fonts

Update font imports in `index.html` and Tailwind config in `tailwind.config.js`.

### Changing API Endpoint

Edit `API_BASE_URL` in `src/services/api.js`:

```javascript
const API_BASE_URL = 'http://your-backend-url';
```

## Troubleshooting

### Port already in use
If port 3000 is taken, Vite will automatically use the next available port.

### Backend connection errors
- Ensure backend is running at `http://localhost:8000`
- Check CORS settings in backend
- Verify API endpoints match between frontend and backend

### Styling issues
- Clear browser cache
- Rebuild Tailwind: `npm run dev` (restart dev server)
- Check for conflicting CSS

## Future Enhancements

- Dark mode toggle
- Entry search and filtering
- Emotion trends visualization
- Export entries to PDF/JSON
- Multi-language support
- Progressive Web App (PWA)
- Offline support

## Contributing

When contributing:
1. Follow the existing code style
2. Test on multiple browsers
3. Ensure accessibility standards are met
4. Add comments for complex logic
5. Update README if adding new features

## License

MIT License

## Support

For issues or questions, please refer to the main project documentation.

---

Made with 💕 for emotional wellness

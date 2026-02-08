# Frontend Architecture - AI Empathy Diary

## Component Hierarchy

```
App.jsx (Root Component)
│
├── Header (Sticky)
│   ├── Sparkles Icon
│   ├── Title: "AI 공감 다이어리 📔"
│   └── Subtitle
│
├── Error Message (Conditional)
│   ├── AlertCircle Icon
│   └── Dismiss Button
│
├── EmotionDisplay.jsx (Conditional - Latest Response)
│   ├── Emotion Badge
│   │   ├── Emoji
│   │   └── Emotion Label
│   └── AI Response Card
│       ├── Heart Icon (decorative)
│       └── Response Text (italic)
│
├── DiaryInput.jsx
│   ├── Label
│   ├── Textarea (ref for focus)
│   ├── Character Counter
│   ├── Error Message (conditional)
│   └── Submit Button
│       ├── Send Icon
│       └── Loading Spinner (conditional)
│
├── Divider
│
├── EntryList.jsx
│   ├── Section Header
│   │   ├── BookOpen Icon
│   │   ├── Title
│   │   └── Entry Count
│   │
│   ├── Empty State (conditional)
│   │   ├── BookOpen Icon
│   │   └── Encouragement Text
│   │
│   ├── EntryCard.jsx[] (mapped)
│   │   ├── Header Row
│   │   │   ├── Emoji + Emotion
│   │   │   ├── Date/Time
│   │   │   └── Delete Button (hover visible)
│   │   │
│   │   ├── User Text (handwriting)
│   │   │
│   │   ├── AI Response Card
│   │   │
│   │   └── Delete Modal (conditional)
│   │       ├── Confirmation Text
│   │       └── Cancel/Delete Buttons
│   │
│   └── Footer Message
│
└── Footer
    ├── Privacy Notice
    └── Credits
```

## State Management

### App.jsx (Main State)

```javascript
State:
├── entries: Array<Entry>        // All diary entries
├── isLoading: boolean            // Submitting new entry
├── isLoadingEntries: boolean     // Loading initial entries
├── latestResponse: Object | null // Latest AI response to show
└── error: string | null          // Error message to display

Effects:
├── useEffect(() => loadEntries(), [])  // Load on mount
└── useEffect(() => clearResponse, [latestResponse])  // Auto-dismiss after 10s

Handlers:
├── loadEntries()
├── handleSubmitEntry(text)
├── handleDeleteEntry(id)
└── dismissError()
```

### DiaryInput.jsx (Local State)

```javascript
State:
├── text: string          // Current input text
├── charCount: number     // Character counter
└── error: string         // Validation error

Ref:
└── textareaRef          // For auto-focus

Handlers:
├── handleTextChange(e)
├── handleSubmit(e)
└── handleKeyDown(e)     // Ctrl+Enter shortcut
```

### EntryCard.jsx (Local State)

```javascript
State:
├── showDeleteConfirm: boolean  // Show confirmation modal
└── isDeleting: boolean         // Delete in progress

Handlers:
├── handleDeleteClick()
├── handleConfirmDelete()
└── handleCancelDelete()
```

## Data Flow

```
User Input
    ↓
DiaryInput.jsx
    ↓
onSubmit(text) → App.jsx
    ↓
handleSubmitEntry(text)
    ↓
apiService.analyzeEntry(text)
    ↓
Backend API: POST /api/analyze
    ↓
Returns: { emotion, ai_response }
    ↓
apiService.createEntry({ text, emotion, ai_response })
    ↓
Backend API: POST /api/entries
    ↓
Returns: { id, created_at, ... }
    ↓
Update State:
├── setLatestResponse({ emotion, aiResponse })
└── setEntries([newEntry, ...prevEntries])
    ↓
UI Updates:
├── EmotionDisplay shows latest response
├── EntryList shows new entry at top
└── DiaryInput clears and refocuses
```

## API Service Layer

```
src/services/api.js
├── axios instance
│   ├── baseURL: http://localhost:8000
│   ├── timeout: 10000ms
│   └── headers: application/json
│
├── analyzeEntry(text)
│   └── POST /api/analyze
│
├── createEntry(entry)
│   └── POST /api/entries
│
├── getEntries()
│   └── GET /api/entries
│
├── deleteEntry(id)
│   └── DELETE /api/entries/{id}
│
└── handleError(error)
    └── Convert HTTP errors to Korean messages
```

## Styling Architecture

### Tailwind Configuration

```javascript
tailwind.config.js
├── Custom Colors
│   ├── cream: { 50, 100, 200, 300 }
│   ├── peach: { 100, 200, 300, 400 }
│   ├── lavender: { 100, 200, 300 }
│   ├── mint: { 100, 200, 300 }
│   └── gold: { 300, 400, 500 }
│
├── Custom Fonts
│   ├── serif: Crimson Text, Noto Serif KR
│   ├── sans: Inter, Noto Sans KR
│   └── handwriting: Patrick Hand, Nanum Pen Script
│
└── Custom Animations
    ├── fade-in: 0.5s ease-in
    ├── slide-up: 0.4s ease-out
    └── pulse-gentle: 2s infinite
```

### Custom CSS Utilities

```css
index.css
├── .text-shadow-warm        // Soft text shadow
├── .card-shadow-warm        // Peach-tinted shadow
├── .paper-texture           // Grid pattern background
├── .loading-spinner         // Spinning circle animation
├── Custom scrollbar styling // Peach-themed scrollbar
└── Focus styles             // Accessible focus rings
```

## Responsive Design

### Breakpoints (Tailwind defaults)

```
Mobile:     < 640px   (base styles)
Tablet:     640px+    (sm:)
Desktop:    1024px+   (lg:)
Wide:       1280px+   (xl:)
```

### Layout Strategy

```
Mobile-First Approach:
├── Single column layout (default)
├── max-w-2xl containers (centered)
├── Full-width components on mobile
├── px-4 padding for consistent margins
└── Stack everything vertically
```

## Performance Optimizations

1. **Code Splitting**: Vite automatically splits chunks
2. **Tree Shaking**: Unused Tailwind classes removed
3. **Component Memoization**: Could add React.memo if needed
4. **Lazy Loading**: Could add for large entry lists
5. **CSS Animations**: Hardware-accelerated transforms
6. **Font Loading**: Preconnect to Google Fonts
7. **Bundle Size**: ~150KB gzipped

## Accessibility Features

### Keyboard Navigation

```
Tab Order:
1. Textarea (auto-focused)
2. Submit button
3. Each entry's delete button
4. Modal buttons (if open)

Shortcuts:
- Ctrl+Enter: Submit entry
- Escape: Close modal (future)
- Tab: Navigate forward
- Shift+Tab: Navigate backward
```

### Screen Reader Support

```
ARIA Labels:
├── Input: aria-label, aria-describedby
├── Buttons: aria-label for icon-only
├── Status: aria-live for dynamic content
├── Modals: role="dialog" (future)
└── Emojis: role="img", aria-label

Semantic HTML:
├── <header>, <main>, <footer>
├── <h1>, <h2>, <h3> hierarchy
├── <form> with <label>
└── <button> instead of div clicks
```

### Color Contrast

```
All text meets WCAG AA (4.5:1):
✓ Gray-800 on Cream-50: 8.2:1
✓ Gray-700 on White: 6.5:1
✓ White on Peach-300: 5.1:1
✓ Red-800 on Red-50: 7.3:1
```

## Error Handling Strategy

```
Error Flow:
1. API call fails
    ↓
2. api.js handleError() catches
    ↓
3. Converts to user-friendly Korean message
    ↓
4. Throws new Error with message
    ↓
5. Component catch block receives error
    ↓
6. setError(error.message)
    ↓
7. Error component displays with AlertCircle
    ↓
8. User can dismiss manually
```

## Future Enhancements (Not Implemented)

- [ ] Dark mode toggle
- [ ] Entry search/filter
- [ ] Emotion trends chart
- [ ] Export to PDF/JSON
- [ ] Infinite scroll for large lists
- [ ] Keyboard shortcut help modal
- [ ] Multi-language toggle
- [ ] PWA manifest for mobile install
- [ ] Service worker for offline support
- [ ] Entry editing functionality
- [ ] Rich text editor
- [ ] Image attachments
- [ ] Voice input
- [ ] Notification reminders

## Development Tools

```
Vite Dev Server:
├── Hot Module Replacement (HMR)
├── Fast refresh for React
├── Instant CSS updates
├── Error overlay
└── Port: 3000 (auto-increments if taken)

Build Output:
├── dist/index.html
├── dist/assets/index-[hash].js
├── dist/assets/index-[hash].css
└── Minified and optimized
```

## Testing Strategy (Future)

```
Unit Tests (Jest + React Testing Library):
├── Component rendering
├── User interactions
├── State updates
└── Error handling

Integration Tests (Playwright):
├── Full user flow
├── API integration
├── Form submission
└── Entry management

Accessibility Tests:
├── axe-core automated checks
├── Keyboard navigation tests
└── Screen reader testing
```

## Deployment Checklist

- [ ] Run `npm run build`
- [ ] Test production build with `npm run preview`
- [ ] Update API_BASE_URL to production backend
- [ ] Configure CORS in backend for production domain
- [ ] Set up HTTPS
- [ ] Add error monitoring (Sentry, etc.)
- [ ] Add analytics (Plausible, etc.)
- [ ] Test on multiple browsers
- [ ] Test on mobile devices
- [ ] Run Lighthouse audit
- [ ] Check accessibility with axe DevTools
- [ ] Deploy to Vercel/Netlify
- [ ] Set up custom domain (optional)

---

**Architecture**: Single Page Application (SPA)
**Pattern**: Component-based with props and state lifting
**Styling**: Utility-first with Tailwind CSS
**State**: Local state with hooks (could add Context/Redux if needed)
**Routing**: None needed (single page)
**API**: REST with Axios

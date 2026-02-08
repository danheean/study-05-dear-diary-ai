# Quick Start Guide - AI Empathy Diary 📔

## 🎯 What You Got

A beautiful, warm diary UI where users write their feelings and receive empathetic AI responses.

## 🚀 Start in 3 Steps

### Step 1: Start Backend
```bash
cd /Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/backend
source venv/bin/activate  # Create if needed: python -m venv venv
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Step 2: Start Frontend (Already Running)
```bash
# Already running at http://localhost:3000
# If not, run:
cd /Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/frontend
npm run dev
```

### Step 3: Open & Use
1. Visit: http://localhost:3000
2. Write: "오늘 정말 힘든 하루였어요"
3. Click: "보내기"
4. Watch: AI detects emotion and responds with warmth

## 📁 Key Files

**Main App**:
- `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/frontend/src/App.jsx`

**Components**:
- `DiaryInput.jsx` - Where users write entries
- `EmotionDisplay.jsx` - Shows AI's emotional response
- `EntryCard.jsx` - Individual diary entry display
- `EntryList.jsx` - List of all entries

**Styling**:
- `index.css` - Tailwind + custom warm styles
- `tailwind.config.js` - Color palette (peach, lavender, cream)

**API**:
- `services/api.js` - Backend communication

## 🎨 Design System

**Colors**:
- Cream: Background (#F5E6D3)
- Peach: Primary (#FFB5A7)
- Lavender: Accent (#F3E8FF)

**Fonts**:
- Noto Serif KR - Headings
- Noto Sans KR - Body
- Nanum Pen Script - User writing

**Animations**:
- Fade in, Slide up, Gentle pulse

## 🔧 Customization

**Change colors**: Edit `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/frontend/tailwind.config.js`

**Change API URL**: Edit `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/frontend/src/services/api.js`
```javascript
const API_BASE_URL = 'http://localhost:8000';
```

**Add emotions**: Update `EMOTION_EMOJIS` in `EmotionDisplay.jsx` and `EntryCard.jsx`

## ✅ Features

- ✅ Real-time character counter (3-300)
- ✅ Emotion detection (14 categories)
- ✅ Empathetic AI responses
- ✅ Entry history with delete
- ✅ Mobile responsive
- ✅ WCAG 2.1 AA accessible
- ✅ Korean language
- ✅ Smooth animations

## 🐛 Quick Fixes

**Backend not connecting**:
```bash
curl http://localhost:8000/health  # Should return {"status": "healthy"}
```

**Frontend styling broken**:
```bash
cd frontend && npm run dev  # Restart dev server
```

**Port conflict**:
- Frontend: Vite auto-selects next port
- Backend: Add `--port 8001` to uvicorn command

## 📚 Full Documentation

- **Setup Guide**: `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/SETUP.md`
- **Completion Report**: `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/COMPLETED.md`
- **Frontend README**: `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/frontend/README.md`
- **Backend README**: `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/backend/README.md`
- **PRD**: `/Users/jurepi/Work/VibeCoding/honggong-vibe-coding/study-05/PRD_AI_Empathy_Diary.md`

## 🎯 Test It

**Happy emotion**:
```
너무 행복한 하루였어요! 승진했어요!
→ Emotion: 행복 😊
```

**Sad emotion**:
```
오늘 정말 힘든 하루였어요
→ Emotion: 슬픔 😢
```

**Anxious emotion**:
```
내일 발표가 있어서 너무 불안해요
→ Emotion: 불안 😰
```

## 💡 Pro Tips

1. **Keyboard shortcut**: Press `Ctrl+Enter` to submit
2. **Auto-dismiss**: Latest AI response auto-hides after 10 seconds
3. **Hover delete**: Hover over entries to reveal delete button
4. **Empty state**: Lovely message when no entries exist
5. **Smooth scroll**: New entries scroll into view automatically

## 🌟 What's Special

- Warm, comforting color palette
- Diary-like paper textures
- Handwriting fonts for authenticity
- Gentle animations, never jarring
- Emotional safety in every detail
- Korean-first design

Ready to provide empathy at scale! 💕

---

**Status**: ✅ Frontend running on http://localhost:3000
**Next**: Start backend and test end-to-end

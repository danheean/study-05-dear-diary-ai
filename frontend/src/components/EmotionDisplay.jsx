import React from 'react';
import { Heart } from 'lucide-react';

// Emotion emoji mapping (matches backend categories)
const EMOTION_EMOJIS = {
  '행복': '😊',
  '슬픔': '😢',
  '불안': '😰',
  '분노': '😠',
  '좌절': '😤',
  '외로움': '😔',
  '감사': '🙏',
  '흥분': '🤩',
  '피곤': '😴',
  '압도됨': '😵',
  '자부심': '😌',
  '평화': '😇',
  '혼란': '😕',
  '희망': '🌟',
};

const EmotionDisplay = ({ emotion, aiResponse }) => {
  const emoji = EMOTION_EMOJIS[emotion] || '😊';

  return (
    <div className="w-full max-w-2xl mx-auto mb-6 animate-slide-up">
      <div className="bg-gradient-to-br from-lavender-100 to-peach-100 rounded-2xl p-6 card-shadow-warm">
        {/* Emotion Badge */}
        <div className="flex items-center gap-2 mb-4">
          <div className="flex items-center gap-2 bg-white/60 backdrop-blur-sm px-4 py-2 rounded-full">
            <span className="text-3xl" role="img" aria-label={emotion}>
              {emoji}
            </span>
            <span className="font-serif font-semibold text-gray-700">
              {emotion}
            </span>
          </div>
        </div>

        {/* AI Response */}
        <div className="relative">
          <div className="absolute -top-2 -left-2 text-peach-300/30">
            <Heart size={24} fill="currentColor" />
          </div>

          <div className="bg-white/80 backdrop-blur-sm rounded-xl p-5 pl-8">
            <p className="text-gray-700 leading-relaxed italic">
              {aiResponse}
            </p>
          </div>

          <div className="mt-3 flex justify-end">
            <span className="text-xs text-gray-500 font-sans">
              AI 공감 메시지
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default EmotionDisplay;

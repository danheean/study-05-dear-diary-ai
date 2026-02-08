import React, { useState } from 'react';
import { Trash2, Calendar } from 'lucide-react';

// Emotion emoji mapping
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

const EntryCard = ({ entry, onDelete }) => {
  const [showDeleteConfirm, setShowDeleteConfirm] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);

  const emoji = EMOTION_EMOJIS[entry.emotion] || '😊';

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    const today = new Date();
    const yesterday = new Date(today);
    yesterday.setDate(yesterday.getDate() - 1);

    // Format time
    const timeStr = date.toLocaleTimeString('ko-KR', {
      hour: '2-digit',
      minute: '2-digit',
    });

    // Check if today, yesterday, or other
    if (date.toDateString() === today.toDateString()) {
      return `오늘 ${timeStr}`;
    } else if (date.toDateString() === yesterday.toDateString()) {
      return `어제 ${timeStr}`;
    } else {
      return date.toLocaleDateString('ko-KR', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
      });
    }
  };

  const handleDeleteClick = () => {
    setShowDeleteConfirm(true);
  };

  const handleConfirmDelete = async () => {
    setIsDeleting(true);
    try {
      await onDelete(entry.id);
    } catch (error) {
      console.error('Failed to delete entry:', error);
      setIsDeleting(false);
      setShowDeleteConfirm(false);
    }
  };

  const handleCancelDelete = () => {
    setShowDeleteConfirm(false);
  };

  return (
    <div className="group bg-white rounded-2xl p-6 card-shadow-warm paper-texture hover:shadow-xl transition-shadow duration-200">
      {/* Header */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-center gap-3">
          <span className="text-2xl" role="img" aria-label={entry.emotion}>
            {emoji}
          </span>
          <div>
            <span className="font-serif font-semibold text-gray-700">
              {entry.emotion}
            </span>
            <div className="flex items-center gap-1 text-xs text-gray-500 mt-1">
              <Calendar size={12} />
              <span>{formatDate(entry.created_at)}</span>
            </div>
          </div>
        </div>

        {/* Delete Button */}
        <button
          onClick={handleDeleteClick}
          disabled={isDeleting}
          className="opacity-0 group-hover:opacity-100 transition-opacity duration-200 p-2 rounded-lg hover:bg-red-50 text-gray-400 hover:text-red-500 focus:opacity-100 focus:outline-none focus:ring-2 focus:ring-red-300"
          aria-label="일기 삭제"
          title="일기 삭제"
        >
          <Trash2 size={18} />
        </button>
      </div>

      {/* User Text */}
      <div className="mb-4">
        <p className="font-handwriting text-lg text-gray-800 leading-relaxed">
          {entry.text}
        </p>
      </div>

      {/* AI Response */}
      <div className="bg-gradient-to-r from-lavender-50 to-peach-50 rounded-xl p-4 border-l-4 border-peach-300">
        <p className="text-sm text-gray-700 leading-relaxed italic">
          {entry.ai_response}
        </p>
      </div>

      {/* Delete Confirmation Modal */}
      {showDeleteConfirm && (
        <div className="fixed inset-0 bg-black/30 backdrop-blur-sm flex items-center justify-center z-50 animate-fade-in">
          <div className="bg-white rounded-2xl p-6 max-w-sm mx-4 card-shadow-warm animate-slide-up">
            <h3 className="font-serif font-semibold text-lg mb-2 text-gray-800">
              일기를 삭제하시겠습니까?
            </h3>
            <p className="text-sm text-gray-600 mb-6">
              삭제된 일기는 복구할 수 없습니다.
            </p>

            <div className="flex gap-3">
              <button
                onClick={handleCancelDelete}
                disabled={isDeleting}
                className="flex-1 px-4 py-2 rounded-xl border-2 border-gray-300 text-gray-700 hover:bg-gray-50 font-medium transition-colors focus:outline-none focus:ring-2 focus:ring-gray-300"
              >
                취소
              </button>
              <button
                onClick={handleConfirmDelete}
                disabled={isDeleting}
                className="flex-1 px-4 py-2 rounded-xl bg-red-500 text-white hover:bg-red-600 font-medium transition-colors focus:outline-none focus:ring-2 focus:ring-red-300 disabled:bg-gray-300 disabled:cursor-not-allowed"
              >
                {isDeleting ? '삭제 중...' : '삭제'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default EntryCard;

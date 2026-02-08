import React, { useState, useRef, useEffect } from 'react';
import { Send } from 'lucide-react';

const DiaryInput = ({ onSubmit, isLoading }) => {
  const [text, setText] = useState('');
  const [charCount, setCharCount] = useState(0);
  const [error, setError] = useState('');
  const textareaRef = useRef(null);

  const MAX_CHARS = 300;
  const MIN_CHARS = 3;

  useEffect(() => {
    // Auto-focus on mount
    if (textareaRef.current) {
      textareaRef.current.focus();
    }
  }, []);

  const handleTextChange = (e) => {
    const newText = e.target.value;

    if (newText.length <= MAX_CHARS) {
      setText(newText);
      setCharCount(newText.length);
      setError('');
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    // Validation
    if (text.trim().length < MIN_CHARS) {
      setError('최소 3자 이상 입력해주세요.');
      return;
    }

    if (text.trim().length > MAX_CHARS) {
      setError(`최대 ${MAX_CHARS}자까지 입력 가능합니다.`);
      return;
    }

    // Clear form and submit
    onSubmit(text.trim());
    setText('');
    setCharCount(0);
    setError('');
  };

  const handleKeyDown = (e) => {
    // Submit on Ctrl+Enter or Cmd+Enter
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      handleSubmit(e);
    }
  };

  const isValid = text.trim().length >= MIN_CHARS && text.trim().length <= MAX_CHARS;
  const charCountColor = charCount > MAX_CHARS * 0.9 ? 'text-peach-400' : 'text-gray-400';

  return (
    <div className="w-full max-w-2xl mx-auto mb-8 animate-fade-in">
      <div className="bg-white rounded-2xl p-6 card-shadow-warm paper-texture">
        <form onSubmit={handleSubmit}>
          <div className="mb-4">
            <label
              htmlFor="diary-input"
              className="block text-lg font-serif font-semibold text-gray-700 mb-3"
            >
              오늘 하루는 어땠나요? 📝
            </label>

            <textarea
              ref={textareaRef}
              id="diary-input"
              value={text}
              onChange={handleTextChange}
              onKeyDown={handleKeyDown}
              disabled={isLoading}
              placeholder="오늘의 감정을 한 줄로 적어주세요. AI가 따뜻하게 공감해드릴게요..."
              className={`
                w-full px-4 py-3 rounded-xl border-2
                font-handwriting text-lg
                resize-none
                focus:outline-none focus:ring-2 focus:ring-peach-300 focus:border-transparent
                disabled:bg-gray-50 disabled:cursor-not-allowed
                ${error ? 'border-red-300 bg-red-50' : 'border-cream-300 bg-cream-50'}
              `}
              rows="4"
              aria-label="일기 입력"
              aria-describedby={error ? 'input-error' : 'input-help'}
            />
          </div>

          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <span
                className={`text-sm ${charCountColor} transition-colors`}
                aria-live="polite"
              >
                {charCount} / {MAX_CHARS}
              </span>

              {error && (
                <span
                  id="input-error"
                  className="text-sm text-red-500 animate-fade-in"
                  role="alert"
                >
                  {error}
                </span>
              )}

              {!error && charCount > 0 && (
                <span
                  id="input-help"
                  className="text-sm text-gray-500"
                >
                  Ctrl+Enter로 제출
                </span>
              )}
            </div>

            <button
              type="submit"
              disabled={!isValid || isLoading}
              className={`
                flex items-center gap-2 px-6 py-2.5 rounded-xl
                font-medium text-white
                transition-all duration-200
                focus:outline-none focus:ring-2 focus:ring-peach-300 focus:ring-offset-2
                ${
                  isValid && !isLoading
                    ? 'bg-gradient-to-r from-peach-300 to-peach-400 hover:from-peach-400 hover:to-peach-400 hover:shadow-lg hover:scale-105'
                    : 'bg-gray-300 cursor-not-allowed'
                }
              `}
              aria-label="일기 제출"
            >
              {isLoading ? (
                <>
                  <div className="loading-spinner w-5 h-5" />
                  <span>분석 중...</span>
                </>
              ) : (
                <>
                  <Send size={18} />
                  <span>보내기</span>
                </>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default DiaryInput;

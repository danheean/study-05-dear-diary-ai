import React from 'react';
import { BookOpen } from 'lucide-react';
import EntryCard from './EntryCard';

const EntryList = ({ entries, onDeleteEntry, isLoading }) => {
  if (isLoading) {
    return (
      <div className="w-full max-w-2xl mx-auto flex justify-center py-12">
        <div className="text-center">
          <div className="loading-spinner mx-auto mb-4" />
          <p className="text-gray-500">일기를 불러오는 중...</p>
        </div>
      </div>
    );
  }

  if (!entries || entries.length === 0) {
    return (
      <div className="w-full max-w-2xl mx-auto">
        <div className="bg-white/50 backdrop-blur-sm rounded-2xl p-12 text-center card-shadow-warm">
          <BookOpen
            size={64}
            className="mx-auto mb-4 text-peach-300"
            strokeWidth={1.5}
          />
          <h3 className="font-serif text-xl font-semibold text-gray-700 mb-2">
            아직 작성한 일기가 없습니다
          </h3>
          <p className="text-gray-600">
            오늘의 감정을 위에 적어보세요.
            <br />
            AI가 따뜻하게 공감해드릴게요.
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="w-full max-w-2xl mx-auto">
      {/* Section Header */}
      <div className="mb-6">
        <h2 className="font-serif text-2xl font-semibold text-gray-800 flex items-center gap-2">
          <BookOpen size={28} className="text-peach-400" />
          <span>나의 감정 기록</span>
          <span className="text-lg font-normal text-gray-500">
            ({entries.length})
          </span>
        </h2>
      </div>

      {/* Entries Grid */}
      <div className="space-y-4">
        {entries.map((entry, index) => (
          <div
            key={entry.id}
            className="animate-fade-in"
            style={{ animationDelay: `${index * 0.05}s` }}
          >
            <EntryCard
              entry={entry}
              onDelete={onDeleteEntry}
            />
          </div>
        ))}
      </div>

      {/* Footer Message */}
      {entries.length > 0 && (
        <div className="mt-8 text-center">
          <p className="text-sm text-gray-500">
            당신의 모든 감정은 소중합니다 💕
          </p>
        </div>
      )}
    </div>
  );
};

export default EntryList;

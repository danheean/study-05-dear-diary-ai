import React, { useState, useEffect } from 'react';
import { Sparkles, AlertCircle } from 'lucide-react';
import DiaryInput from './components/DiaryInput';
import EmotionDisplay from './components/EmotionDisplay';
import EntryList from './components/EntryList';
import apiService from './services/api';

function App() {
  const [entries, setEntries] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [isLoadingEntries, setIsLoadingEntries] = useState(true);
  const [latestResponse, setLatestResponse] = useState(null);
  const [error, setError] = useState(null);

  // Load entries on mount
  useEffect(() => {
    loadEntries();
  }, []);

  // Clear latest response after 10 seconds
  useEffect(() => {
    if (latestResponse) {
      const timer = setTimeout(() => {
        setLatestResponse(null);
      }, 10000);
      return () => clearTimeout(timer);
    }
  }, [latestResponse]);

  const loadEntries = async () => {
    setIsLoadingEntries(true);
    setError(null);

    try {
      const data = await apiService.getEntries();
      // Sort entries by newest first
      const sortedEntries = data.entries.sort((a, b) =>
        new Date(b.created_at) - new Date(a.created_at)
      );
      setEntries(sortedEntries);
    } catch (err) {
      console.error('Failed to load entries:', err);
      setError(err.message);
    } finally {
      setIsLoadingEntries(false);
    }
  };

  const handleSubmitEntry = async (text) => {
    setIsLoading(true);
    setError(null);
    setLatestResponse(null);

    try {
      // Step 1: Analyze the entry (emotion + AI response)
      const analysisResult = await apiService.analyzeEntry(text);

      // Step 2: Create the entry in database
      const newEntry = await apiService.createEntry({
        text: text,
        emotion: analysisResult.emotion,
        ai_response: analysisResult.ai_response,
      });

      // Step 3: Update UI
      setLatestResponse({
        emotion: analysisResult.emotion,
        aiResponse: analysisResult.ai_response,
      });

      // Add new entry to the beginning of the list
      setEntries(prevEntries => [newEntry, ...prevEntries]);

      // Scroll to show the new response
      setTimeout(() => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }, 100);

    } catch (err) {
      console.error('Failed to submit entry:', err);
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDeleteEntry = async (id) => {
    try {
      await apiService.deleteEntry(id);
      // Remove entry from state
      setEntries(prevEntries => prevEntries.filter(entry => entry.id !== id));
    } catch (err) {
      console.error('Failed to delete entry:', err);
      setError(err.message);
      throw err; // Re-throw to let EntryCard handle it
    }
  };

  const dismissError = () => {
    setError(null);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-cream-50 via-cream-100 to-peach-100 paper-texture">
      {/* Header */}
      <header className="bg-white/60 backdrop-blur-md border-b border-cream-200 sticky top-0 z-40 card-shadow-warm">
        <div className="max-w-4xl mx-auto px-4 py-4">
          <div className="flex items-center justify-center gap-2">
            <Sparkles className="text-gold-500" size={28} />
            <h1 className="font-serif text-3xl font-bold text-gray-800 text-shadow-warm">
              AI 공감 다이어리 📔
            </h1>
          </div>
          <p className="text-center text-sm text-gray-600 mt-1">
            당신의 감정을 따뜻하게 공감하는 안전한 공간
          </p>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-4xl mx-auto px-4 py-8">
        {/* Error Message */}
        {error && (
          <div className="w-full max-w-2xl mx-auto mb-6 animate-slide-up">
            <div className="bg-red-50 border-l-4 border-red-400 rounded-xl p-4 flex items-start gap-3">
              <AlertCircle className="text-red-500 flex-shrink-0 mt-0.5" size={20} />
              <div className="flex-1">
                <p className="text-red-800 text-sm font-medium">
                  {error}
                </p>
              </div>
              <button
                onClick={dismissError}
                className="text-red-500 hover:text-red-700 font-bold"
                aria-label="오류 메시지 닫기"
              >
                ×
              </button>
            </div>
          </div>
        )}

        {/* Latest AI Response */}
        {latestResponse && (
          <EmotionDisplay
            emotion={latestResponse.emotion}
            aiResponse={latestResponse.aiResponse}
          />
        )}

        {/* Diary Input Form */}
        <DiaryInput
          onSubmit={handleSubmitEntry}
          isLoading={isLoading}
        />

        {/* Divider */}
        <div className="w-full max-w-2xl mx-auto my-12">
          <div className="flex items-center gap-4">
            <div className="flex-1 h-px bg-gradient-to-r from-transparent via-peach-200 to-transparent" />
            <span className="text-sm text-gray-400 font-serif">과거의 기록</span>
            <div className="flex-1 h-px bg-gradient-to-r from-transparent via-peach-200 to-transparent" />
          </div>
        </div>

        {/* Entry List */}
        <EntryList
          entries={entries}
          onDeleteEntry={handleDeleteEntry}
          isLoading={isLoadingEntries}
        />
      </main>

      {/* Footer */}
      <footer className="max-w-4xl mx-auto px-4 py-8 mt-16">
        <div className="text-center text-sm text-gray-500">
          <p className="mb-2">
            모든 일기는 안전하게 보관됩니다 🔒
          </p>
          <p className="text-xs text-gray-400">
            AI Empathy Diary · Made with 💕 for your emotional wellness
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;

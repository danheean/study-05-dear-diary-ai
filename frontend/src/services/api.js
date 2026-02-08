import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 35000, // 35 seconds to account for free AI model latency
  headers: {
    'Content-Type': 'application/json',
  },
});

// API service functions
export const apiService = {
  /**
   * Analyze diary entry to detect emotion and get empathetic response
   * @param {string} text - User's diary entry text
   * @returns {Promise<{emotion: string, ai_response: string}>}
   */
  async analyzeEntry(text) {
    try {
      const response = await api.post('/api/analyze', { text });
      return response.data;
    } catch (error) {
      console.error('Error analyzing entry:', error);
      throw this.handleError(error);
    }
  },

  /**
   * Create a new diary entry
   * @param {Object} entry - Entry data {text, emotion, ai_response}
   * @returns {Promise<Object>} Created entry with id and timestamp
   */
  async createEntry(entry) {
    try {
      const response = await api.post('/api/entries', entry);
      return response.data;
    } catch (error) {
      console.error('Error creating entry:', error);
      throw this.handleError(error);
    }
  },

  /**
   * Get all diary entries
   * @returns {Promise<{entries: Array, total: number}>}
   */
  async getEntries() {
    try {
      const response = await api.get('/api/entries');
      return response.data;
    } catch (error) {
      console.error('Error fetching entries:', error);
      throw this.handleError(error);
    }
  },

  /**
   * Delete a diary entry by ID
   * @param {number} id - Entry ID to delete
   * @returns {Promise<void>}
   */
  async deleteEntry(id) {
    try {
      await api.delete(`/api/entries/${id}`);
    } catch (error) {
      console.error('Error deleting entry:', error);
      throw this.handleError(error);
    }
  },

  /**
   * Handle API errors and return user-friendly messages
   * @param {Error} error - Error object from axios
   * @returns {Error} Error with user-friendly message
   */
  handleError(error) {
    if (error.response) {
      // Server responded with error status
      const status = error.response.status;
      const message = error.response.data?.detail || error.response.data?.message;

      switch (status) {
        case 400:
          return new Error(message || '입력 내용을 확인해주세요.');
        case 404:
          return new Error('요청하신 내용을 찾을 수 없습니다.');
        case 429:
          return new Error('요청이 너무 많습니다. 잠시 후 다시 시도해주세요.');
        case 500:
          return new Error('서버에 문제가 발생했습니다. 잠시 후 다시 시도해주세요.');
        case 503:
          return new Error('AI 서비스에 연결할 수 없습니다. 잠시 후 다시 시도해주세요.');
        default:
          return new Error(message || '오류가 발생했습니다.');
      }
    } else if (error.request) {
      // Request made but no response
      return new Error('서버에 연결할 수 없습니다. 인터넷 연결을 확인해주세요.');
    } else {
      // Error in request setup
      return new Error(error.message || '알 수 없는 오류가 발생했습니다.');
    }
  },
};

export default apiService;

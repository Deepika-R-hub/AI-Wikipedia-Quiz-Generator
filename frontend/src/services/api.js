import axios from 'axios';

const BASE_URL = 'http://127.0.0.1:8000';

const api = axios.create({
  baseURL: BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const generateQuiz = async (url) => {
  try {
    const response = await api.post('/generate_quiz', { url });
    return response.data;
  } catch (error) {
    throw error.response?.data?.detail || 'Failed to generate quiz';
  }
};

export const getHistory = async () => {
  try {
    const response = await api.get('/history');
    return response.data;
  } catch (error) {
    throw error.response?.data?.detail || 'Failed to fetch history';
  }
};

export const getQuizById = async (id) => {
  try {
    const response = await api.get(`/quiz/${id}`);
    return response.data;
  } catch (error) {
    throw error.response?.data?.detail || 'Failed to fetch quiz';
  }
};

export default api;
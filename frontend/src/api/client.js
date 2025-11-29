import axios from 'axios';

const api = axios.create({
    baseURL: 'https://backend-el1hfg2hs-8t6q2i4rkeudgjws-projects.vercel.app/api', // Vercel production backend
    headers: {
        'Content-Type': 'application/json',
    },
});

// Add auth token interceptor
api.interceptors.request.use((config) => {
    // Use the widget token - matches WIDGET_API_TOKEN in backend .env
    const token = localStorage.getItem('widget_token') || 'secret';
    config.headers.Authorization = `Bearer ${token}`;
    console.log('API Request to:', config.baseURL + config.url);
    return config;
});

export default api;

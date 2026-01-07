/**
 * Service Layer - Comunicação com a API
 * Separação clara entre componentes e lógica de API
 */
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

/**
 * Interceptor para tratamento de erros padronizado
 */
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response) {
      // Erro com resposta do servidor
      const message = error.response.data?.error || error.response.data?.message || 'Erro ao processar requisição';
      return Promise.reject(new Error(message));
    } else if (error.request) {
      // Erro de rede
      return Promise.reject(new Error('Erro de conexão. Verifique se o servidor está rodando.'));
    } else {
      // Outro tipo de erro
      return Promise.reject(error);
    }
  }
);

export const productService = {
  /**
   * Lista todos os produtos
   */
  getAll: async () => {
    const response = await api.get('/products/');
    return response.data;
  },

  /**
   * Busca um produto por ID
   */
  getById: async (id) => {
    const response = await api.get(`/products/${id}/`);
    return response.data;
  },

  /**
   * Cria um novo produto
   */
  create: async (productData) => {
    const response = await api.post('/products/', productData);
    return response.data;
  },

  /**
   * Atualiza um produto (PUT - completo)
   */
  update: async (id, productData) => {
    const response = await api.put(`/products/${id}/`, productData);
    return response.data;
  },

  /**
   * Atualiza um produto parcialmente (PATCH)
   */
  updatePartial: async (id, productData) => {
    const response = await api.patch(`/products/${id}/`, productData);
    return response.data;
  },

  /**
   * Deleta um produto
   */
  delete: async (id) => {
    await api.delete(`/products/${id}/`);
    return true;
  },
};

export default api;



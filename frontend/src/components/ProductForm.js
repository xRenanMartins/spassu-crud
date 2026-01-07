/**
 * Componente de Formulário para Criar/Editar Produto
 * Componente funcional com hooks
 */
import React, { useState } from 'react';
import { useProductContext } from '../context/ProductContext';

const ProductForm = ({ product = null, onSuccess = null, onCancel = null }) => {
  const { createProduct, updateProduct, loading, error } = useProductContext();
  const [formData, setFormData] = useState({
    name: product?.name || '',
    description: product?.description || '',
    price: product?.price || '',
    stock: product?.stock || '',
  });
  const [formError, setFormError] = useState(null);
  const [successMessage, setSuccessMessage] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
    setFormError(null);
  };

  const validateForm = () => {
    if (!formData.name.trim()) {
      setFormError('Nome é obrigatório');
      return false;
    }
    if (formData.name.trim().length < 3) {
      setFormError('Nome deve ter pelo menos 3 caracteres');
      return false;
    }
    if (!formData.description.trim()) {
      setFormError('Descrição é obrigatória');
      return false;
    }
    if (!formData.price || parseFloat(formData.price) <= 0) {
      setFormError('Preço deve ser maior que zero');
      return false;
    }
    if (formData.stock === '' || parseInt(formData.stock) < 0) {
      setFormError('Estoque não pode ser negativo');
      return false;
    }
    return true;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setFormError(null);
    setSuccessMessage(null);

    if (!validateForm()) {
      return;
    }

    try {
      const productData = {
        name: formData.name.trim(),
        description: formData.description.trim(),
        price: parseFloat(formData.price),
        stock: parseInt(formData.stock),
      };

      if (product) {
        await updateProduct(product.id, productData);
        setSuccessMessage('Produto atualizado com sucesso!');
      } else {
        await createProduct(productData);
        setSuccessMessage('Produto criado com sucesso!');
        setFormData({
          name: '',
          description: '',
          price: '',
          stock: '',
        });
      }

      if (onSuccess) {
        onSuccess();
      }
    } catch (err) {
      setFormError(err.message);
    }
  };

  return (
    <form onSubmit={handleSubmit}>
      {error && <div className="error">{error}</div>}
      {formError && <div className="error">{formError}</div>}
      {successMessage && <div className="success">{successMessage}</div>}

      <div className="form-group">
        <label htmlFor="name">Nome *</label>
        <input
          type="text"
          id="name"
          name="name"
          value={formData.name}
          onChange={handleChange}
          placeholder="Ex: Notebook Dell"
          required
        />
      </div>

      <div className="form-group">
        <label htmlFor="description">Descrição *</label>
        <textarea
          id="description"
          name="description"
          value={formData.description}
          onChange={handleChange}
          placeholder="Descrição detalhada do produto"
          required
        />
      </div>

      <div className="form-group">
        <label htmlFor="price">Preço (R$) *</label>
        <input
          type="number"
          id="price"
          name="price"
          value={formData.price}
          onChange={handleChange}
          placeholder="0.00"
          step="0.01"
          min="0.01"
          required
        />
      </div>

      <div className="form-group">
        <label htmlFor="stock">Estoque *</label>
        <input
          type="number"
          id="stock"
          name="stock"
          value={formData.stock}
          onChange={handleChange}
          placeholder="0"
          min="0"
          required
        />
      </div>

      <div className="button-group">
        <button
          type="submit"
          className="button button-primary"
          disabled={loading}
        >
          {loading ? 'Salvando...' : product ? 'Atualizar' : 'Criar Produto'}
        </button>
        {onCancel && (
          <button
            type="button"
            className="button button-secondary"
            onClick={onCancel}
            disabled={loading}
          >
            Cancelar
          </button>
        )}
      </div>
    </form>
  );
};

export default ProductForm;



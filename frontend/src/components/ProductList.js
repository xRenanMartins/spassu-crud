/**
 * Componente de Lista de Produtos
 * Componente funcional com hooks
 */
import React, { useState } from 'react';
import { useProductContext } from '../context/ProductContext';
import ProductModal from './ProductModal';

const ProductList = () => {
  const { products, loading, error, deleteProduct, loadProducts } = useProductContext();
  const [editingProduct, setEditingProduct] = useState(null);
  const [showModal, setShowModal] = useState(false);

  const productsKey = products.length > 0 
    ? `products-${products.map(p => p.id).sort().join('-')}`
    : 'empty';

  const handleEdit = (product) => {
    setEditingProduct(product);
    setShowModal(true);
  };

  const handleDelete = async (id) => {
    if (window.confirm('Tem certeza que deseja deletar este produto?')) {
      try {
        await deleteProduct(id);
      } catch (err) {
        alert(`Erro ao deletar: ${err.message}`);
      }
    }
  };

  const handleModalClose = () => {
    setShowModal(false);
    setEditingProduct(null);
  };

  const handleFormSuccess = () => {
    handleModalClose();
    loadProducts();
  };

  const formatPrice = (price) => {
    return new Intl.NumberFormat('pt-BR', {
      style: 'currency',
      currency: 'BRL',
    }).format(price);
  };

  if (loading && products.length === 0) {
    return <div className="loading">Carregando produtos...</div>;
  }

  if (error) {
    return <div className="error">Erro ao carregar produtos: {error}</div>;
  }

  return (
    <>
      {loading && products.length > 0 && (
        <div className="loading">Atualizando...</div>
      )}

      {products.length === 0 ? (
        <p>Nenhum produto cadastrado ainda.</p>
      ) : (
        <div style={{ overflowX: 'auto' }}>
          <table className="table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Nome</th>
                <th>Descrição</th>
                <th>Preço</th>
                <th>Estoque</th>
                <th>Status</th>
                <th>Ações</th>
              </tr>
            </thead>
            <tbody key={productsKey}>
              {products.map((product) => (
                <tr key={`product-${product.id}`}>
                  <td>{product.id}</td>
                  <td>{product.name}</td>
                  <td>{product.description.substring(0, 50)}...</td>
                  <td>{formatPrice(product.price)}</td>
                  <td>{product.stock}</td>
                  <td>
                    <span
                      className={`badge ${
                        product.stock > 0 ? 'badge-success' : 'badge-danger'
                      }`}
                    >
                      {product.stock > 0 ? 'Disponível' : 'Sem Estoque'}
                    </span>
                  </td>
                  <td>
                    <div className="actions">
                      <button
                        className="button button-primary"
                        style={{ padding: '6px 12px', fontSize: '14px' }}
                        onClick={() => handleEdit(product)}
                      >
                        Editar
                      </button>
                      <button
                        className="button button-danger"
                        style={{ padding: '6px 12px', fontSize: '14px' }}
                        onClick={() => handleDelete(product.id)}
                      >
                        Deletar
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {showModal && (
        <ProductModal
          product={editingProduct}
          onClose={handleModalClose}
          onSuccess={handleFormSuccess}
        />
      )}
    </>
  );
};

export default ProductList;



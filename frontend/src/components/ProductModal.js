/**
 * Componente Modal para Edição de Produto
 * Componente funcional
 */
import React from 'react';
import ProductForm from './ProductForm';

const ProductModal = ({ product, onClose, onSuccess }) => {
  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h2>{product ? 'Editar Produto' : 'Novo Produto'}</h2>
          <button className="close-button" onClick={onClose}>
            ×
          </button>
        </div>
        <ProductForm product={product} onSuccess={onSuccess} onCancel={onClose} />
      </div>
    </div>
  );
};

export default ProductModal;




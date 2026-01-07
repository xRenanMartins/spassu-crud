/**
 * Context API para compartilhar estado de produtos entre componentes
 * Evita prop drilling e garante sincronização automática
 */
import React, { createContext, useContext } from 'react';
import { useProducts } from '../hooks/useProducts';

const ProductContext = createContext(null);

export const ProductProvider = ({ children }) => {
  const productsData = useProducts();
  
  return (
    <ProductContext.Provider value={productsData}>
      {children}
    </ProductContext.Provider>
  );
};

export const useProductContext = () => {
  const context = useContext(ProductContext);
  if (!context) {
    throw new Error('useProductContext deve ser usado dentro de ProductProvider');
  }
  return context;
};



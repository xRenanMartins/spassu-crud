import React from 'react';
import { ProductProvider } from './context/ProductContext';
import ProductList from './components/ProductList';
import ProductForm from './components/ProductForm';
import './App.css';

function App() {
  return (
    <ProductProvider>
      <div className="App">
        <div className="container">
          <div className="header">
            <h1>🛍️ Spassu CRUD</h1>
            <p>Gerenciamento de Produtos</p>
          </div>
          
          <div className="card">
            <h2>Criar Novo Produto</h2>
            <ProductForm />
          </div>
          
          <div className="card">
            <h2>Lista de Produtos</h2>
            <ProductList />
          </div>
        </div>
      </div>
    </ProductProvider>
  );
}

export default App;



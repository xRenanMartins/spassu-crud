module.exports = {
  webpack: {
    configure: (webpackConfig) => {
      // Fix webpack-dev-server deprecation warning
      // Migrate from deprecated onBeforeSetupMiddleware to setupMiddlewares
      if (webpackConfig.devServer) {
        const devServer = webpackConfig.devServer;
        
        // Store original callbacks if they exist
        const onBeforeSetupMiddleware = devServer.onBeforeSetupMiddleware;
        const onAfterSetupMiddleware = devServer.onAfterSetupMiddleware;
        const originalSetupMiddlewares = devServer.setupMiddlewares;
        
        // Remove deprecated options
        delete devServer.onBeforeSetupMiddleware;
        delete devServer.onAfterSetupMiddleware;
        
        // Create or update setupMiddlewares
        devServer.setupMiddlewares = (middlewares, server) => {
          // Call onBeforeSetupMiddleware if it existed
          if (typeof onBeforeSetupMiddleware === 'function') {
            onBeforeSetupMiddleware(server);
          }
          
          // Call original setupMiddlewares if it existed
          let result = middlewares;
          if (typeof originalSetupMiddlewares === 'function') {
            result = originalSetupMiddlewares(middlewares, server);
          }
          
          // Call onAfterSetupMiddleware if it existed
          if (typeof onAfterSetupMiddleware === 'function') {
            onAfterSetupMiddleware(server);
          }
          
          return result;
        };
      }
      
      return webpackConfig;
    },
  },
};


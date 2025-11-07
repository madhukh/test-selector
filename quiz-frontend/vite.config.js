import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  build: {
    outDir: 'dist',
    lib: {
      entry: 'src/main.jsx',
      name: 'TestSelectorQuiz',
      fileName: 'quiz-app',
      formats: ['iife'] // Standalone bundle for browser
    },
    rollupOptions: {
      // Externalize React - loaded from CDN
      external: ['react', 'react-dom'],
      output: {
        globals: {
          react: 'React',
          'react-dom': 'ReactDOM'
        },
        entryFileNames: 'quiz-app.js', // Exact filename without format suffix
        assetFileNames: (assetInfo) => {
          if (assetInfo.name === 'style.css') return 'quiz-app.css';
          return assetInfo.name;
        }
      }
    },
    // Optimize for production
    minify: 'terser',
    terserOptions: {
      compress: {
        drop_console: true, // Remove console.logs in production
        drop_debugger: true
      }
    }
  },
  css: {
    postcss: './postcss.config.js'
  }
});

/**
 * Vercel Web Analytics Integration for Chainlit
 * This script injects Vercel Analytics into the Chainlit application
 */

(function() {
  // Create and inject the Vercel Analytics script
  const script = document.createElement('script');
  script.src = 'https://cdn.vercel-insights.com/v1/script.js';
  script.defer = true;
  
  // Append to document head
  document.head.appendChild(script);
  
  console.log('Vercel Analytics initialized');
})();

import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss()],
  build: {
    rolldownOptions: {
      input: {
        main: 'index.html',
        interiorDesign: 'interior-design.html',
        architecturalDesign: 'architectural-design.html',
        modularKitchen: 'modular-kitchen.html',
        bespokeFurnitures: 'bespoke-furnitures.html',
        aboutUs: 'about-us.html',
        newsEvents: 'news-events.html',
        contactUs: 'contact-us.html',
        powaiProject: 'powai-project.html',
      },
    },
  },
  server: {
    host: true,
    allowedHosts: true, // Allows access from any mobile phone, laptop, or external network via Pinggy
  },
})

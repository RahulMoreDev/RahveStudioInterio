import { ChevronUp } from 'lucide-react'
export default function Footer(){
 return <>
  <footer className="site-footer">
   <img className="lamp lamp-left" src="/images/left-lamp.webp" alt="" aria-hidden="true"/>
   <img className="lamp lamp-right" src="/images/right-lamp.webp" alt="" aria-hidden="true"/>
   <div className="footer-main">
    <a className="footer-brand" href="#top"><span>CasaInterio</span><small>ARCHITECTS</small></a>
    <address><p>Address: Ayodhya Nagar, Nagpur | Pune</p><a href="tel:9404479185">Mobile No: 9404479185</a><a href="mailto:interiorkshitija24@gmail.com">Email: interiorkshitija24@gmail.com</a><p className="footer-socials"><a href="https://www.instagram.com/casainterio.design/" target="_blank" rel="noreferrer" aria-label="Instagram @casainterio.design"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg></a><a href="https://www.facebook.com/casainterio.design/" target="_blank" rel="noreferrer" aria-label="Facebook @casainterio.design"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-8h2.7l.4-3h-3.1V8.1c0-.9.3-1.5 1.6-1.5h1.7V3.9c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3V10H7.3v3h2.8v8h3.4Z"/></svg></a><span>@casainterio.design</span></p></address>
    <nav className="footer-links" aria-label="Footer navigation"><h2>Pages</h2><a href="#top">HOME</a><a href="#project-info">ABOUT US</a><a href="#gallery">PROJECTS</a><a href="#description">NEWS & EVENTS</a><a href="#enquiry">CONTACT US</a></nav>
   </div>
   <p className="footer-credit">Designed by Rahul More</p>
  </footer>
  <a className="scroll-button" href="#top" aria-label="Back to top"><ChevronUp/><ChevronUp/></a>
 </>
}

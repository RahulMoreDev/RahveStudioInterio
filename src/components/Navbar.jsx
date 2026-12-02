import { useEffect, useState } from 'react'
import { Menu, X } from 'lucide-react'

const links = [['Home','#top'],['About','#project-info'],['Projects','#gallery'],['News & Events','#description'],['Contact','#enquiry']]

export default function Navbar() {
  const [open,setOpen]=useState(false)
  const [scrolled,setScrolled]=useState(false)
  useEffect(()=>{
    const update=()=>setScrolled(window.scrollY>24)
    update(); window.addEventListener('scroll',update,{passive:true})
    return ()=>window.removeEventListener('scroll',update)
  },[])
  useEffect(()=>{document.body.style.overflow=open?'hidden':'';return()=>{document.body.style.overflow=''}},[open])
  return <header className={`site-header${scrolled?' is-scrolled':''}`}>
    <a className="brand" href="#top" aria-label="RAHVÉ Studio home">
      <img src="/images/rahve-logo.png" alt="RAHVÉ Studio logo" /><span>RAHVÉ</span><small>STUDIO</small>
    </a>
    <nav className="desktop-nav" aria-label="Primary navigation">{links.map(([label,href])=><a key={label} href={href}>{label}</a>)}</nav>
    <button className="menu-button" type="button" aria-label="Toggle navigation" aria-expanded={open} onClick={()=>setOpen(!open)}>
      {open?<X/>:<Menu/>}
    </button>
    <div className={`mobile-menu${open?' is-open':''}`}>{links.map(([label,href])=><a key={label} href={href} onClick={()=>setOpen(false)}>{label}</a>)}</div>
  </header>
}

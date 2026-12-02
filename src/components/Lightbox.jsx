import { useEffect } from 'react'
import { AnimatePresence,motion,useReducedMotion } from 'framer-motion'
import { ChevronLeft,ChevronRight,X } from 'lucide-react'
export default function Lightbox({images,index,onChange,onClose}){
 const reduceMotion=useReducedMotion()
 useEffect(()=>{
  if(index===null)return
  const key=e=>{if(e.key==='Escape')onClose();if(e.key==='ArrowLeft')onChange((index-1+images.length)%images.length);if(e.key==='ArrowRight')onChange((index+1)%images.length)}
  document.body.style.overflow='hidden';window.addEventListener('keydown',key)
  return()=>{document.body.style.overflow='';window.removeEventListener('keydown',key)}
 },[index,images.length,onChange,onClose])
 return <AnimatePresence>{index!==null&&<motion.div className="lightbox" role="dialog" aria-modal="true" initial={{opacity:0}} animate={{opacity:1}} exit={{opacity:0}}>
  <button className="lightbox-close" type="button" onClick={onClose} aria-label="Close"><X/></button>
  <button className="lightbox-prev" type="button" onClick={()=>onChange((index-1+images.length)%images.length)} aria-label="Previous"><ChevronLeft/></button>
  <motion.img key={images[index].src} src={images[index].src} alt={images[index].alt} initial={reduceMotion?false:{opacity:0,scale:1.03,clipPath:'inset(8% 0 0)'}} animate={{opacity:1,scale:1,clipPath:'inset(0)'}} transition={reduceMotion?{duration:0}:{duration:.9,ease:[.22,1,.36,1]}}/>
  <button className="lightbox-next" type="button" onClick={()=>onChange((index+1)%images.length)} aria-label="Next"><ChevronRight/></button>
 </motion.div>}</AnimatePresence>
}

import { useState } from 'react'
import { motion, useReducedMotion } from 'framer-motion'
export default function BeforeAfterSlider(){
 const [position,setPosition]=useState(50)
 const reduceMotion=useReducedMotion()
 const reveal=reduceMotion?{}:{
  initial:{opacity:0,y:18,clipPath:'inset(12% 0 0)'},
  whileInView:{opacity:1,y:0,clipPath:'inset(0)'},
  viewport:{once:true,amount:.2},
  transition:{duration:1,ease:[.22,1,.36,1]}
 }
 return <div className="before-after" style={{'--position':`${position}%`}}>
  <motion.img className="before-image" src="/images/Powai R 05 before.webp" alt="Dining area before renovation" {...reveal}/>
  <div className="after-clipping"><motion.img src="/images/Powai R 05.webp" alt="Dining area after renovation" {...reveal}/></div>
  <input aria-label="Before and after comparison" type="range" min="0" max="100" value={position} onChange={e=>setPosition(e.target.value)}/>
  <span className="slider-line" aria-hidden="true"><span/></span><b className="before-label">BEFORE</b><b className="after-label">AFTER</b>
 </div>
}

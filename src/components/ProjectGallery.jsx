import { useState } from 'react'
import { motion, useReducedMotion } from 'framer-motion'
import Lightbox from './Lightbox.jsx'
import BeforeAfterSlider from './BeforeAfterSlider.jsx'

const images=[
['Powai R 18.webp','Living room with bespoke seating and warm pendant light','Living Room'],
['Powai R 02.webp','Powai residence lounge detailing','Living Lounge'],
['Powai R 07.webp','Living room bar corner and storage','Bar Corner'],
['mandir-new.webp','Pooja niche with backlit Om detail','Pooja Room'],
['bedroom-new.webp','Modern bedroom with textured grey panelling','Bedroom'],
['clean-6.webp','Designer pendant lighting detail','Pendant Lighting'],
['clean-7.webp','Sculptural chandelier with ambient light','Chandelier'],
['dining-8-hd.webp','Dining area with blue crockery unit and floral arrangement','Dining Area'],
['living-9-hd.webp','Living room with geometric wall and wooden shelving','Living Room'],
['living-10-hd.webp','Living room with wood panel and white seating','Living Room']
].map(([file,alt,caption])=>({src:`/images/${file}`,alt,caption}))

export default function ProjectGallery(){
 const [index,setIndex]=useState(null)
 const reduceMotion=useReducedMotion()
 return <section id="gallery" className="project-gallery">
  <div className="gallery-grid">{images.map((image,i)=><motion.button className={`gallery-item gallery-item-${i+1}`} type="button" key={image.src} onClick={()=>setIndex(i)} initial={reduceMotion?false:{opacity:0,y:26}} whileInView={reduceMotion?undefined:{opacity:1,y:0}} transition={reduceMotion?{duration:0}:{duration:.95,delay:(i%4)*.08,ease:[.22,1,.36,1]}} viewport={{once:true,amount:.12}} aria-label={`Open ${image.caption}`}><motion.img src={image.src} alt={image.alt} loading="lazy" initial={reduceMotion?false:{opacity:0,y:18,clipPath:'inset(12% 0 0)'}} whileInView={reduceMotion?undefined:{opacity:1,y:0,clipPath:'inset(0)'}} transition={reduceMotion?{duration:0}:{duration:1,delay:(i%4)*.08,ease:[.22,1,.36,1]}} whileHover={reduceMotion?undefined:{scale:1.05}} viewport={{once:true,amount:.12}}/><span>{image.caption}</span></motion.button>)}</div>
  <BeforeAfterSlider/>
  <Lightbox images={images} index={index} onChange={setIndex} onClose={()=>setIndex(null)} />
 </section>
}

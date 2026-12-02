import { motion, useReducedMotion } from 'framer-motion'

export default function ProjectHero(){
  const reduceMotion=useReducedMotion()
  return <section id="top" className="project-hero">
    <div className="hero-image-wrap">
      <motion.img
        src="/supplied/home-hero.jpeg"
        alt="Pink and wood bedroom interior"
        fetchPriority="high"
        initial={reduceMotion?false:{opacity:0,y:18,scale:1.06,clipPath:'inset(12% 0 0)'}}
        animate={reduceMotion?{opacity:1,y:0,scale:1,clipPath:'inset(0)'}:{opacity:1,y:0,scale:[1.06,1.015],clipPath:'inset(0)'}}
        transition={reduceMotion?{duration:0}:{opacity:{duration:1.05,ease:[.22,1,.36,1]},y:{duration:1.05,ease:[.22,1,.36,1]},clipPath:{duration:1.05,ease:[.22,1,.36,1]},scale:{duration:18,ease:'easeInOut',repeat:Infinity,repeatType:'reverse'}}}
      />
    </div>
  </section>
}

import { motion } from 'framer-motion'
export default function ProjectDescription(){
 const blocks=[
 ['The living room','The living room combines fluted storage, warm pendant lighting, rafter panelling and a quiet mix of neutral upholstery. The composition remains functional while every element contributes to a cohesive sense of balance.'],
 ['The dining and kitchen','The dark wooden finish and green upholstery create an intimate dining setting within the living room. Moroccan-inspired tiles, ceramic cabinetry, a fluted glass shutter and a white quartz platform bring pattern and utility into careful equilibrium.'],
 ['Bedrooms and bathroom','Pastel wardrobes, integrated study areas, rattan, green panelling and backlit mirrors introduce softness and rhythm. Brick-effect wall tiles, quartz, wooden storage and full-height mirrors give the bathroom a composed architectural character.']
 ]
 return <section id="description" className="project-description">{blocks.map(([title,copy])=><motion.article key={title} initial={{opacity:0,y:24}} whileInView={{opacity:1,y:0}} viewport={{once:true,amount:.2}}><h2>{title}</h2><p>{copy}</p></motion.article>)}</section>
}

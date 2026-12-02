import { motion } from 'framer-motion'

export default function ProjectInfo(){
  const specs=[['LOCATION','Powai'],['YEAR OF COMPLETION','2023'],['CARPET AREA','945 sq. ft.'],['DESIGN STYLE','Interior Design']]
  return <section id="project-info" className="project-info">
    <motion.div className="title-block" initial={{opacity:0,y:20}} whileInView={{opacity:1,y:0}} viewport={{once:true,amount:.25}}>
      <h1><span />POWAI PROJECT, 2BHK<span /></h1>
      <dl>{specs.map(([label,value])=><div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}</dl>
    </motion.div>
    <motion.div className="project-overview" initial={{opacity:0,y:24}} whileInView={{opacity:1,y:0}} viewport={{once:true,amount:.25}}>
      <p>This 2BHK Powai Residence strikes a balance between modern aesthetics and minimalism, incorporating a 945 sq. ft. carpet area designed around the client’s requirement to use every corner of the home thoughtfully.</p>
      <p>Starting with the living room, the composition brings together bespoke storage at the entrance foyer, warm pendant lighting and carefully balanced design elements.</p>
    </motion.div>
  </section>
}

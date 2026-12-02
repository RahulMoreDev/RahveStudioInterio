import Navbar from './components/Navbar.jsx'
import ProjectHero from './components/ProjectHero.jsx'
import ProjectInfo from './components/ProjectInfo.jsx'
import ProjectGallery from './components/ProjectGallery.jsx'
import ProjectDescription from './components/ProjectDescription.jsx'
import EnquiryForm from './components/EnquiryForm.jsx'
import Footer from './components/Footer.jsx'
import './project.css'

export default function App() {
  return (
    <>
      <Navbar />
      <main>
        <ProjectHero />
        <ProjectInfo />
        <ProjectGallery />
        <ProjectDescription />
        <EnquiryForm />
      </main>
      <Footer />
    </>
  )
}
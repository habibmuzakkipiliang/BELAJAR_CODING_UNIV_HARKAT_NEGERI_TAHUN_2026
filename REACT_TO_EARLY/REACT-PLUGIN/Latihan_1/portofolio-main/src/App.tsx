import Header from "./components/Header"
import Hero from "./components/Hero";
import Tentang from "./components/Tentang";
import Skills from "./components/Skills";
import KartuProyek from "./components/KartuProyek";
import Kontak from "./components/Kontak";
import SumberBelajar from "./components/SumberBelajar";
import Footer from "./components/Footer";
import "./App.css"
import { skill } from "./data/DaftarSkill";

export default function App() {
  return (
    <>
      <Header />
      <Hero />

      <div className="wrap layout">
        <main>
          <Tentang />
          <Skills daftar={["HTML", "CSS", "JavaScript", "Dart"]} />
          {skill.map((item) => {
            return <KartuProyek id={item.id} nama={item.nama} proyek={item.proyek} deskripsi={item.deskripsi} tahun={item.tahun}/>
          })}
          <Kontak />
        </main>
        <SumberBelajar />
      </div>

      <Footer />
    </>
  );
}
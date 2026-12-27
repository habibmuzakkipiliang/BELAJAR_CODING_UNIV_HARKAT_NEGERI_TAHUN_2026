import Header from "./component/Header"
import KartuProyek from "./component/KartuProyek"
import Navbar from "./component/Navbar"
import "./style.css";

const proyek = [
  {
    id: 1,
    judul: "Portofolio",
    proyek: "React",
    deskripsi: "Website portofolio.",
    tahun: 2026,
  },
  {
    id: 2,
    judul: "Kalkulator",
    proyek: "JavaScript",
    deskripsi: "Aplikasi kalkulator.",
    tahun: 2025,
  },
];

export default function App() {
  return (
    <>
      <Navbar />
      <Header />

      <main>
        <section className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {proyek.map((item) => (
            <KartuProyek
              key={item.id}
              nama={item.judul}
              proyek={item.proyek}
              deskripsi={item.deskripsi}
              tahun={item.tahun}
            />
          ))}
        </section>
      </main>
    </>
  );
}
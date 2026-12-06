import Header from "./component/Header"
import KartuProyek from "./component/KartuProyek"
import Navbar from "./component/Navbar"

export default function App() {
  return (
    <>
    <Navbar/>
    <Header/>
    <KartuProyek nama="portofolio" proyek="react"/>
    <KartuProyek nama="kalkulator" proyek="javascript"/>
    </>
  )
}

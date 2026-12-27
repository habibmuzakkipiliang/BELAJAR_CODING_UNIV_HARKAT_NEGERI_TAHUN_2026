import { useState } from "react"

interface Proyek {
    id: number,
    nama : string,
    proyek : string,
    deskripsi?: string,
    tahun : number,
}

export default function KartuProyek({nama, proyek, deskripsi, tahun}: Proyek) {

    const [like, setLike] = useState(0);

    return (
        <div>
            <section id="karya">
                <h2>Karya</h2>
                <article className="panel">
                    <h3>{nama}</h3>
                    <p>{proyek}</p>
                    <p>{deskripsi}</p>
                    <p>{tahun}</p>
                    <button onClick={() => setLike(like + 1)}>{like} HALO HAI</button>
                    <button onClick={() => setLike(like + 1)}>{like} RUN NAU HAI</button>
                </article>
            </section>
        </div>
    )
}
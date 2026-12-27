import { useState } from "react";

interface Proyek {
    nama: string;
    proyek: string;
    deskripsi: string;
    tahun: number;
}

export default function KartuProyek({
    nama,
    proyek,
    deskripsi,
    tahun,
}: Proyek) {
    const [like, setLike] = useState(0);

    return (
        <article className="p-3 bg-panel text-krem border-4 shadow-keras">
            <h3 className="text-xl font-bold text-kuning">{nama}</h3>
            <p className="text-sm text-muted">{tahun}</p>
            <p className="mt-2 font-medium text-krem">{proyek}</p>

            {deskripsi && (
                <p className="mt-2 text-muted">{deskripsi}</p>
            )}

            <button
                onClick={() => setLike(like + 1)}
                className="mt-4 px-4 py-2 bg-kuning text-navy border-4 border-krem shadow-keras-kecil hover:bg-hijau"
            >
                Like {like}
            </button>
        </article>
    );
}
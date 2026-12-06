interface Proyek {
    nama : string,
    proyek : string,
}

export default function KartuProyek({nama, proyek}: Proyek) {
    return (
        <div>
            <h3>{ nama }</h3>
            <p>Proyek : { proyek }</p>
        </div>
    )
}
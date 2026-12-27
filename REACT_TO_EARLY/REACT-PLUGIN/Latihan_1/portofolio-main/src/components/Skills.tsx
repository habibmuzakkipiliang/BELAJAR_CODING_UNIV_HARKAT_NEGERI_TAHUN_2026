interface SkillProps {
  daftar: string[];
}

export default function Skill({ daftar }: SkillProps) {
  return (
    <section id="skill">
      <h2>Skill</h2>
      <ul className="skills">
        {daftar.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </section>
  );
}
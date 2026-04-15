const alunos = [
    { nome: "Ana Silva", nota: 8.5, idade: 16, turma: "3A", faltas: 2 },
    { nome: "João Santos", nota: 6.0, idade: 17, turma: "3B", faltas: 8 },
    { nome: "Maria Oliveira", nota: 9.0, idade: 16, turma: "3A", faltas: 0 },
    { nome: "Pedro Costa", nota: 4.5, idade: 17, turma: "3B", faltas: 12 },
    { nome: "Julia Lima", nota: 7.5, idade: 16, turma: "3A", faltas: 3 },
    { nome: "Carlos Mendes", nota: 5.5, idade: 17, turma: "3B", faltas: 7 },
    { nome: "Beatriz Rocha", nota: 8.0, idade: 16, turma: "3A", faltas: 1 },
    { nome: "Lucas Ferreira", nota: 6.5, idade: 17, turma: "3B", faltas: 5 }
];

// 1. Alunos aprovados (nota >= 6.0)
const alunosAprovados = alunos.filter(aluno => aluno.nota >= 6.0);
console.log("Alunos Aprovados:", alunosAprovados);

// 2. Apenas os nomes dos alunos
console.log("--- Nomes dos Alunos ---");
alunos.map(aluno => aluno.nome).forEach(nome => console.log(nome));

// 3. Array de strings formatadas e boletim completo
console.log("--- Boletim Completo ---");
const boletim = alunos.map(aluno => {
    const status = aluno.nota >= 6.0 ? "Aprovado" : "Reprovado";
    return `${aluno.nome} - Nota: ${aluno.nota.toFixed(1)} - Status: ${status}`;
});
boletim.forEach(linha => console.log(linha));

// 4. Média geral da turma
const mediaGeral = alunos.reduce((soma, aluno) => soma + aluno.nota, 0) / alunos.length;
console.log(`\nMédia Geral da Turma: ${mediaGeral.toFixed(2)}`);

// 5. Agrupar alunos por turma
const agrupadoPorTurma = alunos.reduce((acc, aluno) => {
    (acc[aluno.turma] = acc[aluno.turma] || []).push(aluno.nome);
    return acc;
}, {});
console.log("Alunos por Turma:", agrupadoPorTurma);

// 6. Alunos em risco de reprovação por falta (> 6)
console.log("--- Alunos em risco de reprovação por falta ---");
alunos.filter(aluno => aluno.faltas > 6).forEach(aluno => console.log(aluno.nome));

// 7. Top 3 melhores alunos da 3A
console.log("--- Melhores Alunos 3A ---");
const top3A = alunos
    .filter(aluno => aluno.turma === "3A")
    .sort((a, b) => b.nota - a.nota)
    .slice(0, 3);
top3A.forEach(aluno => console.log(`${aluno.nome}: ${aluno.nota}`));

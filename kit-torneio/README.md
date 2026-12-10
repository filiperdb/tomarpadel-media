# Kit de torneio TomarPadel

Tudo o que se fez no Torneio de Natal 2026, pronto para repetir noutro torneio mudando só a ficha.

## 1. Ficha do torneio (`config/<slug>.json`)

Copiar `config/natal-2026.json` e mudar:

| Campo | O que é |
|---|---|
| `slug` | o endereço do torneio no site (`tomarpadel.pt/torneio/<slug>`); é daqui que vêm equipas, jogos, resultados e imperiais |
| `nome` | nome que aparece no chip (ex.: "Torneio da Primavera") |
| `formato` | `equipas` ou `duplas` (muda "EQUIPA"/"DUPLA" e, nas duplas sem nome, mostra os dois jogadores) |
| `cor` | cor principal do torneio; o kit faz os tons claro, escuro e suave |
| `pontos_vitoria`, `passam_final` | regras da fase de grupos (Natal: 2 pontos por vitória, passam 2) |
| `campos` | ordem dos campos no story "Jogos a decorrer" |
| `cores_categorias` | opcional; se faltar, usa a paleta da TV |
| `patrocinador` | `null` se não houver; senão nome e logos (branco e azul) em `assets/logos/` |
| `barril` | `{"ativo": false}` ou marca e logos |
| `foto_atletas` | opcional, para o "Começa hoje" (PNG com fundo transparente em `assets/`) |

Grupos múltiplos por categoria (Grupo A, Grupo B) e fases de eliminação (quartos, meias, final) são lidos do site automaticamente.

## 2. Gerar peças

```
python3 gerar.py <slug> comeca-hoje [sexta-feira]
python3 gerar.py <slug> ao-vivo "Sábado · 5 Dezembro · 16:00"
python3 gerar.py <slug> classificacao <claro|azul> <post|story> "<dia>" "<subtítulo>"
python3 gerar.py <slug> finais
python3 gerar.py <slug> campeoes "Categoria=foto.jpg" ...
python3 gerar.py <slug> classificacao-final <claro|azul> <post|story>
python3 gerar.py <slug> barril-vencedor [foto.jpg]
python3 gerar.py <slug> galeria "Dia 2" "Sábado, 5 de dezembro" foto1.jpg foto2.jpg ...
```

Saem em `saida/<slug>/`. A marca de água para o Lightroom está em `assets/logos/TP-marca-de-agua-branco.png`.

## 3. Plano de publicações

**Antes (1 a 2 semanas)**
- Post e story de anúncio com o cartaz do torneio.
- Post e story a promover a página ao vivo do torneio no site.
- Se houver: patrocinador oficial, fotógrafo, Barril (com print da app), sorteio.
- Na véspera ou no dia: "Começa hoje" (post e story) com os primeiros jogos.

**Durante (publica-se direto, sem esperar aprovação)**
- "Jogos a decorrer" a meio de cada sessão (ex.: sexta 22:00, sábado 13:00, domingo 12:00).
- Classificação no fim de cada dia (story à noite, post na manhã seguinte às 10:00).
- Classificação a meio do dia de sábado (story).
- Antes das finais: classificação final dos grupos (story) e "Finais de hoje" (story; mostrar antes ao Filipe).
- Galeria de fotos de cada dia (carrossel até 20 fotos, capa com título e data, símbolo TP em todas; mostrar capas ao Filipe).

**Depois**
- Campeões (19:30 do último dia): carrossel com capa clara e uma foto por categoria, mais stories por categoria. Confirmar os campeões com o Filipe antes.
- Classificação final (dia seguinte 10:00).
- Vencedor do Barril (dia seguinte 17:30), com a foto da entrega.
- Galeria do último dia e reel do evento.

## 4. Regras

- PT-PT. Nunca usar travessões (—).
- Feed: alternar claro e azul; a cor do torneio conta como terceiro tom. Fotos são neutras.
- Em cima só a data ou o dia e o logo. Nunca repetir "TomarPadel 2.0 Tomar" quando o logo já aparece.
- Legendas das classificações: 1 ou 2 emojis no máximo. Nunca nomear o fotógrafo nas legendas.
- Stories preenchem o ecrã dentro da zona segura (y 200 a 1700). O kit avisa se passar.
- Nunca cortar cabeças nem nomes (o kit reduz a letra em nomes compridos).
- Campeões e finalistas vêm do resultado da final, não da tabela de grupos.
- Horários normais: dias úteis 18:30, domingo 11:00.
- Depois de cada publicação: atualizar `agenda.json` (estado, legenda, imagens, pedido) e confirmar no Buffer que saiu. Se falhar, avisar o Filipe e não republicar às cegas.
- Plano grátis do Buffer: no máximo 10 publicações em fila.
- Antes de agendar conteúdo normal, confirmar no perfil do Instagram que não foi já publicado.

## 5. O que se corrigiu do Natal

- Classificação calculada a partir dos jogos da API (já não depende de ler a página nem de nomes de categorias fixos).
- Finais e campeões resolvem "1.º lugar / 2.º lugar" pela classificação, e o 1.º e 2.º da classificação final seguem o resultado da final.
- "Finais de hoje" só mostra uma equipa quando a passagem é matematicamente certa.
- Rodapé muda conforme a fase (grupos, antes das finais, final).
- Títulos e nomes compridos já não saem do ecrã.

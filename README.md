# slide-do-centro-cirurgico

Slides sobre **Centro Cirúrgico: gestão, rotina e segurança do paciente**, para uma aula do curso técnico de enfermagem.

## O que há em cada pasta

| Pasta | O que é | Quando usar |
|---|---|---|
| `apresentacao-com-fotos/` | 28 slides com pouco texto, fotos reais e a fala nas anotações | **Versão para apresentar** |
| `apresentacao-ilustrada/` | 15 slides com pouco texto e desenhos | Alternativa sem fotos |
| `versao-estudo/` | 19 slides com o conteúdo escrito | Estudar |
| `atlas-pdf/` | PDF de 12 páginas, em estilo de atlas | Imprimir ou enviar |
| `rascunhos/texto-29-slides/` | Versão longa, não finalizada | Só consulta |

O PDF abre direto em `atlas-pdf/centro-cirurgico-canvas-design.pdf`.

## Como os slides estão guardados

Em cada `project/`:

- `deck.json`: título e ordem dos slides
- `deck.css`: cores e letras
- `slides/<nome>.html`: um arquivo por slide. O bloco `<aside>` é a fala de quem apresenta

As imagens com endereço `/_blob/...` só carregam na página de slides do Claude. As fotos da versão para apresentar estão em `apresentacao-com-fotos/fotos/`, com o nome do slide. As quatro fotos pequenas da `versao-estudo/` não estão aqui, porque a origem delas não é conhecida.

## Como gerar de novo

Requer Python 3. As prévias e o PDF também usam Node com Playwright, e `monta.py` usa ImageMagick.

```bash
cd apresentacao-com-fotos
python3 monta.py   # recorta as fotos originais (uh/, gv/, gr/) para fotos/
python3 gen.py     # escreve project/
node ver.js        # prévias em shots/
```

- Texto dos slides: `gen.py`. Fala: `notas_base.py`.
- Versão ilustrada: `python3 gen.py` e `node shot.js`, em `apresentacao-ilustrada/`.
- PDF: `python3 atlas.py` e `node render.js`, em `atlas-pdf/`.

## Créditos

| Slides | Fonte | Licença |
|---|---|---|
| 5 e 17 | [HC-UFG/Ebserh](https://www.gov.br/hubrasil/pt-br/hospitais-universitarios/regiao-centro-oeste/hc-ufg/comunicacao/noticias/centro-de-material-e-esterilizacao-do-hc-ufg-passa-a-funcionar-em-novo-espaco-no-edificio-de-internacao) | CC BY-ND 3.0 |
| 11 | [Huap-UFF/Ebserh](https://www.gov.br/hubrasil/pt-br/hospitais-universitarios/regiao-sudeste/huap-uff/comunicacao/noticias/huap-uff-abre-novo-centro-cirurgico-no-ambulatorio) | CC BY-ND 3.0 |
| 14 | [HU-Unifap/Ebserh](https://www.gov.br/hubrasil/pt-br/comunicacao/noticias/hospital-da-rede-ebserh-no-amapa-inaugurou-unidade-de-bloco-cirurgico-nesta-sexta-feira-10) | CC BY-ND 3.0 |
| 15 | Eddie Harrison, Wikimedia Commons | Domínio público |
| 22 | Tyrona Lawson, Wikimedia Commons | Domínio público |
| Demais | [Unsplash](https://unsplash.com/license) | Licença Unsplash |

As fotos CC BY-ND não podem ser recortadas nem alteradas. As fontes em `atlas-pdf/fonts/` usam a SIL Open Font License, com o texto na mesma pasta. As referências do conteúdo estão no último slide de fontes ou referências de cada versão.

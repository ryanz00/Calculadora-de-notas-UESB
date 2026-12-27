# Calculadora de notas UESB

Calculadora para estudantes da UESB descobrirem se já passaram por média ou quanto precisam tirar na prova final.

**Acesse: https://ryanz00.github.io/Calculadora-de-notas-UESB/**

Funciona no navegador do computador ou do celular, sem instalar nada.

## Como usar

1. Digite a média de cada uma das três unidades.
2. Clique em **Calcular Prova Final**.
3. Veja sua média parcial, sua situação e, se for para a final, a nota necessária.

## Como o cálculo funciona

A média parcial é a média simples das três unidades:

```
média parcial = (unidade 1 + unidade 2 + unidade 3) / 3
```

Com média parcial 7,0 ou maior, o estudante é aprovado direto. Abaixo disso, vai para a prova final, em que a média parcial tem peso 7, a prova tem peso 3 e é preciso chegar a 5,0:

```
nota necessária = (50 - 7 × média parcial) / 3
```

| Situação | Resultado |
| --- | --- |
| Média parcial a partir de 7,0 | Aprovado |
| Nota necessária de até 9,9 | Prova final |
| Nota necessária acima de 9,9 | Reprovado |

**Exemplo:** com 6,0, 5,0 e 7,0, a média parcial é 6,0. A nota necessária é (50 - 42) / 3 ≈ 2,7.

## Aviso

Este é um projeto independente, sem vínculo oficial com a UESB. A nota exibida é arredondada para uma casa decimal, então considere uma pequena margem e confirme sua situação com o professor ou o colegiado.

## Tecnologias

HTML, CSS e JavaScript puro, em um único arquivo: [`index.html`](index.html).

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).

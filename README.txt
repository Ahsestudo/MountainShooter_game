# 🎮 Mountain Shooter

Um jogo 2D desenvolvido com **Python + Pygame**, onde o jogador enfrenta ondas de inimigos e um boss final em um cenário com efeitos visuais dinâmicos e power-ups.

---

## 🚀 Funcionalidades

* 🎯 Sistema de fases progressivas
* 👾 Inimigos com comportamento dinâmico (movimento em onda)
* 🧠 Boss com modo "rage"
* 💥 Sistema de explosões animadas
* ⚡ Power-ups:

  * ❤️ Vida
  * 🔫 Tiro duplo
  * ⚡ Tiro rápido
* 🌌 Fundo com efeito **parallax**
* 🎮 Modo:

  * Solo
  * Coop (2 jogadores)
* 🏆 Sistema de ranking com banco de dados (SQLite)

---

## 🛠️ Tecnologias utilizadas

* Python 3
* Pygame
* SQLite3

---

## 📂 Estrutura do Projeto

```
code/
│
├── Game.py
├── Player.py
├── Enemy.py
├── Boss.py
├── Background.py
├── Level.py
├── Menu.py
├── Assets.py
├── Explosion.py
├── PowerUp.py
├── PlayerShot.py
├── EnemyShot.py
├── Const.py
│
database/
├── db.py
└── score_repository.py
│
main.py
```

---

## ▶️ Como executar

1. Instale as dependências:

```bash
pip install pygame
```

2. Execute o jogo:

```bash
python main.py
```

---

## 🎮 Controles

### 👤 Jogador 1

* W → Cima
* S → Baixo
* A → Esquerda
* D → Direita
* SPACE → Atirar

### 👤 Jogador 2 (Modo Coop)

* ↑ ↓ ← → → Movimento
* SHIFT DIREITO → Atirar

### 🧭 Menu

* ↑ ↓ → Navegar
* ENTER → Selecionar
* ESC → Voltar

---

## 🧠 Mecânicas do jogo

* Cada fase tem tempo limitado
* Ao chegar na última fase → aparece o **Boss**
* O boss entra em modo "rage" quando perde metade da vida
* Power-ups aparecem aleatoriamente ao derrotar inimigos
* O jogo termina quando:

  * Todos os jogadores morrem
  * Tempo do boss acaba
  * Boss é derrotado (vitória)

---

## 💾 Banco de Dados

O jogo salva automaticamente os scores em:

```
game.db
```

* Armazena nome, pontuação e data
* Exibe Top 10 no menu

---

## 📸 Melhorias futuras

* Adicionar sprites animados
* Sons mais avançados
* Sistema de níveis com dificuldade crescente
* Efeitos visuais (partículas)
* Menu com mouse
* Versão web ou mobile

---

## 👨‍💻 Autor

Desenvolvido por **Alexssandro Ferreira da Silva**
💼 Designer & Desenvolvedor

---

## ⭐ Objetivo do projeto

Este projeto foi criado para:

* Portfólio profissional
* Prática de Pygame
* Demonstração de arquitetura orientada a objetos

---

## 📌 Licença

Este projeto é livre para uso educacional e portfólio.

---

🔥 Se você gostou do projeto, deixe uma estrela no repositório!

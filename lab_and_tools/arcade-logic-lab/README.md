# Arcade Logic Lab

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla-F7DF1E?style=flat-square&logo=javascript&logoColor=111827)
![Zero Build](https://img.shields.io/badge/Build-Zero--Dependency-16a34a?style=flat-square)
![GitHub Pages](https://img.shields.io/badge/Hosted-GitHub%20Pages-222222?style=flat-square&logo=github)
![Status](https://img.shields.io/badge/Status-Learning%20Archive-64748b?style=flat-square)

A minimal, zero-build repository for studying simple browser game logic in HTML, CSS, and JavaScript—hosted on GitHub Pages.

> **Note:** This repository is a personal learning sandbox and reference archive, **not** a finished game engine or portfolio showcase. I did not invent these games or their core algorithms. Selected snippets were adapted from earlier references and drafted with AI assistance, and I am pausing new builds here to focus on fundamentals.

## Scope
- **In scope (currently built):** The landing hub (`index.html`), this `README.md`, and three self-contained starter board games (`tic-tac-toe/`, `connect-four/`, `checkers/`).
- **Out of scope:** Backend services, accounts, leaderboards, or sound effects.

## Status

| Game | Status | What Is Actually Here |
| :--- | :--- | :--- |
| **Tic-Tac-Toe** | Live | Arrays, winning-line checks, score bar, and turn switching |
| **Connect Four** | Live | 2D grid gravity, score bar, and 4-direction win scanning |
| **Mini Checkers** | Live | Basic move rules, captures, score bar, and king promotion |

---

## Structure

```text
arcade-logic-lab/
├── index.html
├── tic-tac-toe/
│   └── index.html
├── connect-four/
│   └── index.html
├── checkers/
│   └── index.html
├── LICENSE
├── .gitignore
└── README.md
```

## Key Takeaways

- Keeping the three working games frozen gives me runnable reference files to read and trace later without pressure to add more.
- Being honest about what is built and what is borrowed matters more than looking complete.
- Broader game notes and personal reflections on classic games I have played live on Blogger rather than inside this repo.

## Stack Boundaries

- **Static Web Layer:** Plain HTML, CSS, and client-side JavaScript only (no build pipeline or server).
- **Game Logic Layer:** Each live game stays isolated in its own subfolder with no shared cross-game coupling.
- **OS / Desktop Layer:** Local utilities stay out of this repository.

## Credits & Historical Lineage

- **Tic-Tac-Toe (Noughts and Crosses):** Traditional paper-and-pencil game traced back to *Terni Lapilli* (ancient Rome, c. 1st century BCE).
- **Connect Four:** Traditional vertical four-in-a-row game published commercially by Milton Bradley (1974), designed by Howard Wexler and Ned Strongin.
- **Checkers (Draughts):** Evolved from *Alquerque* and medieval European variants into modern 8×8 rules.
- **Code reuse & AI assistance:** Selected snippets are adapted/borrowed from earlier reference implementations and drafted with AI assistance.

## License

This repository's code is licensed under the MIT License—see [LICENSE](LICENSE) for details. Historical game rules remain in the public domain or under their respective terms.

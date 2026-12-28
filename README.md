# 3D printing skills for AI assistants

Two skills that turn an idea or a 3D file into something you can show. Made and tested with Claude. Other assistants that read `SKILL.md` files may work too, but have not been tested.

![Laptop stand on a desk](zoltex999-makerworld/images/desk.jpg)

| Skill | You give | You get |
|---|---|---|
| [zoltex999-makerworld](zoltex999-makerworld) | A sentence, such as "a stand for my laptop" | A printable model, a short film, five renders and two covers |
| [zoltex999-renders](zoltex999-renders) | Your 3D file | Five realistic pictures of it |

Both show you a preview and wait for your "go" before the long part.

## Install

**Claude Code:** install both skills with one line in your terminal:

```bash
claude plugin marketplace add zoltex999/3d-skills && claude plugin install zoltex999-3d@zoltex999
```

**Any other assistant:** open [INSTALL_PROMPT.md](INSTALL_PROMPT.md), copy the block and paste it into your AI assistant. It asks which skill you want, then installs it.

**By hand:** open a skill's folder for its guide: how to install it, how to use it, and what to do when something goes wrong.

The pictures are renders, not photos. Print a test before you trust a model.

The skills themselves are in [plugin](plugin), packaged as a Claude plugin. [plugin-no-scripts](plugin-no-scripts) holds a second version without any script: Claude writes the tools itself from written instructions. It is slower the first time, and results vary more.

Licence: [PolyForm Noncommercial 1.0.0](LICENSE).

Made by zoltex999 with Claude. Not affiliated with Anthropic, Bambu Lab or MakerWorld.

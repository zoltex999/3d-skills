# Install prompt

Copy the block below with the button in its top right corner, then paste it into your AI assistant. It works with Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode and other assistants that can run commands. In a chat app without commands, it guides you step by step.

It asks which skill you want before it installs anything.

```text
Help me install skills from this GitHub repository: https://github.com/zoltex999/3d-skills

Talk to me in the language I use. If I have only pasted this prompt, use the language of my system or of our conversation, and English if you cannot tell.

STEP 1. ASK ME, THEN WAIT
Ask me this one question and stop until I answer:
Which skill do you want?
1. zoltex999-makerworld: describe an object, get a printable 3D model, a short film, realistic renders and covers.
2. zoltex999-renders: give a 3D file (STL, 3MF, STEP, OBJ, GLB, PLY), get realistic pictures of it.
3. Both.
Do not download or install anything before my answer.

STEP 2. CHECK WHERE YOU ARE
Find out, without asking me when you can check it yourself:
- which assistant or app you are
- whether you can run commands and write files on my computer
- which system it is: macOS, Linux, Windows or WSL
If you cannot run commands on my computer, go to STEP 5.

STEP 3. INSTALL
Pick the personal skills folder that your own documentation gives. If you do not know it, use this list:
- Claude Code: ~/.claude/skills
- Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode and most others: ~/.agents/skills
On Windows, ~ means %USERPROFILE%.

Then:
1. Download the repository into a new temporary folder, with git clone --depth 1, or as a ZIP from https://github.com/zoltex999/3d-skills/archive/refs/heads/main.zip if git is missing. If access is refused, the repository may be private: tell me and stop. Never ask me to paste a password or a token.
2. The skills are in plugin/skills/ of the repository. Read SKILL.md and the files in scripts/ of each skill I chose. Tell me in one or two sentences what they do, and warn me if anything looks unsafe.
3. If a skill with the same name is already installed, ask me before you replace it.
4. Copy only the folders I chose from plugin/skills/, whole, into the skills folder. Keep their names. The result must be <skills folder>/<skill name>/SKILL.md with scripts/ beside it.
5. Remove only the temporary folder that you created.
Change nothing else on my computer. Do not use sudo or administrator rights.

STEP 4. CHECK AND REPORT
Check that each SKILL.md is in place and that its name matches its folder. Then tell me, briefly:
- what was installed, and where
- whether I must restart you or open a new chat
- one sentence I can type to try each skill
- that the first use runs scripts/setup.sh, which downloads Blender and Python packages. Do not run it now. Ask me first when the time comes.
- that both skills need Python 3.13. If I have another version, suggest a virtual environment
- on Windows, that the scripts need bash, so WSL is the safest choice
- on a Mac with an Intel chip or on Linux ARM, that these skills will not work, because Blender has no module for them
- for zoltex999-makerworld, that it also needs ffmpeg, npm, the cairo library and a C compiler. Check whether they are there and tell me what is missing. Do not install them without asking.
Never say that something is installed if you have not checked it. Then stop.

STEP 5. IF YOU CANNOT RUN COMMANDS ON MY COMPUTER
Say so, then guide me one step at a time for the app I am using:
- If the app accepts skills as a file, give me the ZIP link for each skill I chose and tell me where to upload it. If you are not sure about the menu names, look them up or say so.
  https://github.com/zoltex999/3d-skills/raw/main/zoltex999-makerworld/zoltex999-makerworld.zip
  https://github.com/zoltex999/3d-skills/raw/main/zoltex999-renders/zoltex999-renders.zip
- If the app has no skills but can run code, tell me to attach the all-in-one file to a new chat with my request.
  https://github.com/zoltex999/3d-skills/raw/main/zoltex999-makerworld/zoltex999-makerworld-a-coller.md
  https://github.com/zoltex999/3d-skills/raw/main/zoltex999-renders/zoltex999-renders-a-coller.md
- If the app cannot run code at all, tell me plainly that these skills will not work there.
```

# Anti-slop images

A skill that makes an AI agent study references, lock a style, write a proper brief, and have a separate critic judge every picture.

**Claude Code:** put the `anti-slop-images` folder in `.claude/skills/` in your project, or in `.claude/skills/` in your home folder for all projects. Then ask for an image as usual, or type `/anti-slop-images`.

**Any other agent:** give it the folder and say: "Read SKILL.md and follow it for every image."

**You need:** an image tool your agent can use, an agent that can see images, and, for the measuring script, Python with `pip install numpy pillow`.

**First run:** collect 5-8 references you admire, then let the agent write `STYLE.md` before it makes anything. When you reject a picture, have the agent add the reason to `references/ai-tells.md`.

The skill does not include an image generator. The starting numbers come from cartoon-style game screens; for other work, rely on your own references.

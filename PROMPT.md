# Prompts

Open this folder in Claude Code, then copy a prompt and paste it in.

## 1. Set everything up

```text
Set up this Claude design kit for me. Read README.md and CUSTOMIZE.md first.

1. Ask me these, a few at a time, and wait for my answers:
   - What do I make most: social posts, brand work, slides, websites, apps, video?
   - What is my brand or business called, and what does it do?
   - What are my colours and fonts? Do I have a logo file or a website you can look at?
   - Which 2 or 3 brands have a look I like, and what do I never want to see?
   If I don't know my colours or fonts, suggest three directions and let me pick.
2. Copy templates/brand.md to my/brand.md and templates/rules.md to my/rules.md, and fill them in from my answers. Show me both and fix what I don't like.
3. Tell me which packs fit my work and why. Install them once I agree, using install.ps1 on Windows or install.sh on Mac or Linux.
4. Check that the skills landed in my .claude/skills folder, and tell me about any errors in plain words.
5. Tell me to restart Claude, then give me the test prompt from PROMPT.md to paste in.

Don't delete or replace anything I already have without asking me.
```

## 2. Test it

```text
Make one 1080x1350 Instagram post announcing my business, using my brand file. Look at the finished image yourself, fix anything that is crowded, misaligned or hard to read on a phone, then show me.
```

## 3. Change how it designs

```text
I want to change how my design setup works: [say what you want, for example "less text on posts, bigger photos, never use gradients"].

Work in my claude-design-setup folder. If it is about my taste or brand, update my/brand.md or my/rules.md. If it needs a skill to work differently, copy that skill from skills/ into my/skills/ and edit the copy, never the original. Show me the change, then run the installer.
```

## 4. Teach it a new skill

```text
Make me a new skill for [the thing you do often, for example "my weekly menu post"]. Ask me for two or three examples I like, then write it in my/skills/<name>/SKILL.md, install it, and try it once so I can judge the result.
```

## 5. Match a look

```text
Here are designs I like: [attach images or paste links]. Tell me what they have in common: spacing, type, colour, photos and layout. Add what fits my brand to my/brand.md, and don't copy any one design.
```

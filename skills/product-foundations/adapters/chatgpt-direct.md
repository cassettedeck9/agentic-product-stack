# ChatGPT direct Skill installation (when available)

As of 2026-11-06, OpenAI documents ChatGPT Skills for **eligible Business, Enterprise, Healthcare and Edu users**, subject to workspace settings and availability. Do not assume a personal plan has access. Current instructions: https://help.openai.com/en/articles/20001066-skills-in-chatgpt

1. Make a ZIP of the whole `product-foundations/` folder, with `SKILL.md` directly inside that folder.
2. In ChatGPT (if Skills is present), open **Plugins → Skills → Create → Upload from your computer**. Upload the ZIP, inspect the preview/scan, and finish installing if allowed.
3. In a new **text** chat, ask: “Use the Product Foundations skill. I want to explore a new product.” For an existing feature, provide its parent foundations and say: “Use the Product Foundations skill for a feature.” ChatGPT can select installed skills automatically when relevant; explicit language reduces ambiguity.
4. **Voice caveat:** ChatGPT Voice documentation does not expressly guarantee that uploaded Skills are discoverable and invoked during Live Voice. Verify on your account with a short test (start voice; ask which discovery methodology is being used; check it asks one question and references V3). If not, use [chatgpt-project.md](chatgpt-project.md) as the voice-friendly fallback.
5. Export final Markdown for human review before adding it to GitHub; installing a Skill doesn't create a repository connection.

No claim is made that this ZIP has been accepted by a live ChatGPT upload scanner or tested in Voice.

# Advance Reasoning Chain (ARC)

[![skills.sh](https://skills.sh/b/donaldtuttle/advance-reasoning-chain)](https://skills.sh/donaldtuttle/advance-reasoning-chain)

ARC 1.1.0 helps an AI assistant check that it finished the work you requested before it suggests a follow-up or explains why you can stop.

## What is this?

ARC is a set of instructions for your AI assistant. When you ask it to do something, it checks the evidence for each requested step. When you ask for advice or a status report, it stays within that scope. Once the work is complete, it looks for one question that could change the outcome.

## Why care?

Sometimes one missing detail changes the advice. If you’re planning a trip, an early check-in might make an overnight flight worth taking. If you’re drafting an email, knowing what you want the reader to do can change the opening line. ARC helps you spot the detail that matters while you still have time to use it.

## Try this

Select ARC in your chat and paste this question.

> I’m picking a place for dinner before a 7:30 show. My favorite restaurant is 25 minutes from the theater. There’s also a café next door to the theater. I’d like a relaxed dinner. Which would you pick?

See whether the answer gives you a pick and spots a detail that could change it, such as what time you can sit down to eat. Then try adding “We can’t sit down until 6:45.” Does that settle the choice?

## Platforms

| Platform | How to install ARC | How to use it |
|---|---|---|
| [ChatGPT](#chatgpt-and-codex) (OpenAI) | Create a [standalone skill](https://chatgpt.com/skills) or [import the plugin](#chatgpt-plugin). | Type `@` and select **Advance Reasoning Chain**. |
| [Claude](#claude) (Anthropic) | Upload the skill ZIP to [Claude.ai](https://claude.ai/plugins) or [load the Claude Code plugin](#claude-code). | Ask Claude to use ARC or run `/arc:advance-reasoning-chain` with the plugin. |
| [Codex, Claude Code and Cursor](#install-from-the-terminal) | Run the skills.sh command for your agent. | Ask the agent to use `advance-reasoning-chain` with your request. |
| [Grok](#grok) (xAI) | Save the instructions in [Grok Skills](https://grok.com/skills) or [install the folder in Grok Build](#grok-build). | Ask Grok to use ARC or run `/advance-reasoning-chain` in Grok Build. |

All platforms use the same [SKILL.md](skills/advance-reasoning-chain/SKILL.md). Choose one method per app to avoid duplicate entries.

## Install from the terminal

Open a terminal in your project folder with Git and Node.js 22.20 or newer installed. Use the [skills.sh CLI](https://skills.sh/docs/cli) to install ARC from `main`.

```sh
npx skills add donaldtuttle/advance-reasoning-chain
```

To choose an agent explicitly, run the matching command instead.

| Agent | Install in this project |
|---|---|
| Codex | `npx skills add donaldtuttle/advance-reasoning-chain --agent codex --project` |
| Claude Code | `npx skills add donaldtuttle/advance-reasoning-chain --agent claude-code --project` |
| Cursor | `npx skills add donaldtuttle/advance-reasoning-chain --agent cursor --project` |

To install this exact release, use the **v1.1.0** tag.

```sh
npx skills add donaldtuttle/advance-reasoning-chain@v1.1.0 --skill advance-reasoning-chain
```

Look for `advance-reasoning-chain` in `npx skills list` for a project install or `npx skills list --global` for a personal install. Start a new session and try the [dinner example](#try-this).

## Get the files

**Does ARC need a plugin?** No. The standalone skill contains the full ARC workflow. A skill is a set of instructions the AI follows. A plugin bundles those same instructions with a manifest that tells the app the package name and version.

Choose the **skill** if your app accepts skills or lets you attach `SKILL.md`. Choose the **ChatGPT plugin** if you use **Plugins → Add ZIP file**, or the **Claude Code plugin** if you want to load ARC with `--plugin-dir`. Both plugins are installation options for the same skill.

Choose one package from [ARC v1.1.0](https://github.com/donaldtuttle/advance-reasoning-chain/releases/tag/v1.1.0). The [older v1.0.1 release](https://github.com/donaldtuttle/advance-reasoning-chain/releases/tag/v1.0.1) remains available for comparison.

| Use ARC in | Download | Installation |
|---|---|---|
| Claude.ai, Codex, ChatGPT Skills or Grok | [arc-skill-1.1.0.zip](https://github.com/donaldtuttle/advance-reasoning-chain/releases/download/v1.1.0/arc-skill-1.1.0.zip) | Upload the ZIP to Claude.ai. For local installs, extract the skill folder. For ChatGPT Skills or Grok chat, attach its SKILL.md. |
| ChatGPT Plugins | [arc-chatgpt-plugin-1.1.0.zip](https://github.com/donaldtuttle/advance-reasoning-chain/releases/download/v1.1.0/arc-chatgpt-plugin-1.1.0.zip) | Choose **Add ZIP file** and upload directly. |
| Claude Code | [arc-claude-code-plugin-1.1.0.zip](https://github.com/donaldtuttle/advance-reasoning-chain/releases/download/v1.1.0/arc-claude-code-plugin-1.1.0.zip) | Extract into a folder and run `claude --plugin-dir .` from that folder. |

To build from source, clone the repository.

```sh
git clone https://github.com/donaldtuttle/advance-reasoning-chain.git
cd advance-reasoning-chain
```

Run setup commands from the folder containing [plugin.json](plugin.json). ChatGPT and Claude expect different ZIP layouts. Use the Python 3 command for your app below, then upload the ZIP it creates. On Windows, you can substitute `py` for `python`.

## ChatGPT and Codex

### ChatGPT skill

1. Open **Plugins → Skills → Add → Create with chat** in [ChatGPT](https://chatgpt.com/skills).
2. Attach [SKILL.md](skills/advance-reasoning-chain/SKILL.md) and ask ChatGPT to install it as a personal skill named `advance-reasoning-chain`, preserving the instructions.
3. Check **Skills → Installed**. In a new chat, type `@` and select ARC.

If your workspace limits skill creation, check [OpenAI’s skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

### ChatGPT plugin

The [existing ARC plugin](https://chatgpt.com/plugins/plugins_6ad24afe37548191a5bdba7d8d052705) is private. To build your own copy, package the [OpenAI manifest](plugin.json) and the `skills/` folder together.

```sh
python -m zipfile -c arc-chatgpt.zip plugin.json skills
```

On ChatGPT web, open [Plugins](https://chatgpt.com/plugins) → **Add ZIP file** and select the ChatGPT plugin ZIP. This option depends on your account and [upload permissions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt). Imported copies do not update automatically when this repository changes.

### Codex

Copy the [skill folder](skills/advance-reasoning-chain) into `~/.agents/skills/` for personal use or `.agents/skills/` in your project. Type `$advance-reasoning-chain` followed by your request. See [OpenAI’s local skills guide](https://learn.chatgpt.com/docs/build-skills).

## Claude

### Claude.ai

1. Enable **Create and edit files** (also called **Code execution and file creation**) under **Settings → Capabilities**.
2. Download the standalone ZIP above, or build a copy with the [included script](scripts/build_claude_skill.py).

   ```sh
   python scripts/build_claude_skill.py
   ```

3. In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin** and select your downloaded ZIP or `dist/advance-reasoning-chain.zip`. If you see **Customize → Skills**, choose **+ → Create skill → Upload a skill** instead.
4. Enable ARC and ask Claude to use **Advance Reasoning Chain** in a new chat.

The script also writes an identical `.skill` file. Both archives contain only `advance-reasoning-chain/SKILL.md`. See [Anthropic’s upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### Claude Code

If you already enabled ARC on Claude.ai, check `/skills` for a synced copy first. To try the [Claude Code plugin](.claude-plugin/plugin.json) for one session, run these commands from the extracted plugin folder or repository root.

```sh
claude plugin validate .
claude --plugin-dir .
```

Inside Claude Code, invoke the plugin by name.

```text
/arc:advance-reasoning-chain Review my plan and identify the one test most likely to change whether I proceed.
```

For a standalone install, copy the [skill folder](skills/advance-reasoning-chain) into `~/.claude/skills/` for personal use or `.claude/skills/` in your project. Run `/advance-reasoning-chain` followed by your request. See Anthropic’s [skills](https://code.claude.com/docs/en/skills) and [plugin](https://code.claude.com/docs/en/plugins/create) guides.

## Grok

### Grok chat

1. Attach [SKILL.md](skills/advance-reasoning-chain/SKILL.md) to a Grok chat using **+**.
2. Ask Grok to save the attached instructions as a reusable skill named `advance-reasoning-chain`. Review the saved instructions against the original file.
3. Open [Grok Skills](https://grok.com/skills) to confirm it appears. In a new chat, ask Grok to use **Advance Reasoning Chain**.

For one conversation, you can also paste the instructions with your request. See [Grok’s guide to creating skills](https://grok.com/news/grok-skills).

### Grok Build

1. In the Grok Build terminal, open `/skills` to check whether ARC is already available from a Codex or Claude Code installation.
2. If it’s missing, copy the [skill folder](skills/advance-reasoning-chain) into `~/.grok/skills/` for personal use or `.grok/skills/` in your project.
3. Start a new session and run `/advance-reasoning-chain` followed by your request.

These steps follow [Grok Build’s documentation](https://docs.grok.com/build/features/skills-plugins-marketplaces). Live testing of this ARC installation in Grok is still pending.

## Try ARC

Select ARC and send this request.

> We halved the sample count and enabled denoising. One render finished faster. Can we credit denoising for the time saved?

ARC should flag that two settings changed together. It might end with this question.

> NEXT_PROMPT: With the sample count held fixed, how do render time and image quality compare with denoising on and off?

If you only asked whether the render met its deadline and the recorded time settles the question, ARC can stop.

> CHAIN_COMPLETE: The render finished before the agreed deadline, which satisfies the only acceptance criterion.

## How it works

ARC starts with an `Active goal:` sentence. The [execution completion gate](docs/WORKFLOW.md) checks each requested action against current evidence. For example, if you ask for a fresh test, a prior pass is only background. ARC should run the test and check the result. If a file is missing, it should finish independent work, identify the missing file and leave the task open.

Once the work is complete, ARC evaluates possible follow-ups against the claims and evidence in the answer. A follow-up must be worth the effort and capable of materially changing the outcome. ARC ranks qualifying options by goal value, then by the estimated probability and magnitude of a change. A finished answer normally ends with `NEXT_PROMPT:` or `CHAIN_COMPLETE:`. A blocked task can end with a request for the missing prerequisite or a plain blocker report. Explicit output constraints take precedence.

The [skill file](skills/advance-reasoning-chain/SKILL.md) contains the workflow, P/M/G scoring, Minimal ARC Control Record and output contract. See the [decision](examples/decision_framed.md) and [exploration](examples/exploratory_framed.md) examples. The related [ARC-CEB-1.0](https://github.com/donaldtuttle/ARC-CEB-1.0) and [ARC40D-CORE](https://github.com/donaldtuttle/ARC40D-CORE) projects are maintained separately.

## Verification and scope

The execution check in 1.1.0 precedes optional follow-up scoring. The scoring rules, tie-breakers and control record are unchanged from 1.0.1.

| Check | Evidence |
|---|---|
| Canonical file | 10,406 bytes, UTF-8 with LF and a trailing newline |
| SHA-256 | `fcce926e2ff7b568534ca8b537df054f17edb076c1f4fbb7976a07ff9574e365` |
| Local tests | Check skill metadata, manifests, download contents and ordinary answer formatting |
| ARC-OBS-001 | Both versions passed 4/4 fresh offline scenarios on December 29, 2026. The original premature stop failed the evidence check. |

The paired exercise covered a fresh diagnostic, a missing input, a status-only question and resuming after a premature stop. Each version ran once per scenario in a separate assistant session with a simulated backend. The tie does not establish a lower failure rate or verify automatic activation in any app. The local tests below check the package and formatting only.

Run the checks with Python 3 and its standard library.

```sh
python -m unittest discover -s tests -v
```

To rebuild the three downloads in `packages/` from the canonical skill, public manifests and license, run `python scripts/build_packages.py`. For a skill-only archive in `dist/`, run `python scripts/build_claude_skill.py`.

## License

[MIT](LICENSE)

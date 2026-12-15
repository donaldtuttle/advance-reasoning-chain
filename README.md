# Advance Reasoning Chain (ARC)

ARC helps you decide whether another round of analysis is worth doing. It answers your request first, then proposes one follow-up that could change the outcome or explains why you can stop.

For example, suppose a team wants to switch render settings after one faster run. The new run used half the samples and enabled denoising. ARC might end its review with this question.

> NEXT_PROMPT: With the sample count held fixed, how do render time and image quality compare with denoising on and off?

If the only acceptance criterion was meeting a deadline and the result already passed, a useful ending might be shorter.

> CHAIN_COMPLETE: The render finished before the agreed deadline, which satisfies the only acceptance criterion.

## Use with Claude Code

### Try it in one session

From a local clone, load this repository as a plugin. The [Claude Code manifest](.claude-plugin/plugin.json) names the plugin `arc`.

```sh
git clone https://github.com/donaldtuttle/advance-reasoning-chain.git
cd advance-reasoning-chain
claude plugin validate .
claude --plugin-dir .
```

Inside Claude Code, invoke the skill directly.

```text
/arc:advance-reasoning-chain Review my plan and identify the one test most likely to change whether I proceed.
```

### Keep it as a standalone skill

Copy the [skill folder](skills/advance-reasoning-chain) into one of these locations. If you already have a customized copy, compare it before replacing it.

| Scope | Installed file |
|---|---|
| Personal | `~/.claude/skills/advance-reasoning-chain/SKILL.md` |
| One project | `<project>/.claude/skills/advance-reasoning-chain/SKILL.md` |

With a standalone installation, use `/advance-reasoning-chain` followed by your request. Pick one installation method to avoid duplicate entries. See Anthropic’s [skills guide](https://code.claude.com/docs/en/skills) and [plugin guide](https://code.claude.com/docs/en/plugins/create).

## Other platforms

**Claude.ai** · Run `python scripts/build_claude_skill.py` and upload `dist/advance-reasoning-chain.zip` under [Customize → Skills](https://claude.ai/customize/skills). The builder also writes the same archive as `dist/advance-reasoning-chain.skill`. Both contain just `advance-reasoning-chain/SKILL.md`.

**ChatGPT** · The [root manifest](plugin.json) describes the skills-only plugin. The [private installation](https://chatgpt.com/plugins/plugins_6ad24afe37548191a5bdba7d8d052705) requires access to its owning account. GitHub changes do not automatically update that installation.

**Grok and other assistants** · Load the [canonical instructions](skills/advance-reasoning-chain/SKILL.md) where custom instructions are supported. A native Grok package has not been tested.

## How it works

ARC starts with an `Active goal:` sentence and completes the answer. It evaluates possible follow-ups against the claims and evidence in that answer. A follow-up must be worth the effort and capable of materially changing the outcome. ARC ranks qualifying options by goal value, then by the estimated probability and magnitude of a change. It ends with exactly one line beginning with `NEXT_PROMPT:` or `CHAIN_COMPLETE:`.

The [skill file](skills/advance-reasoning-chain/SKILL.md) contains the workflow, P/M/G scoring, Minimal ARC Control Record and output contract. See the [decision](examples/decision_framed.md) and [exploration](examples/exploratory_framed.md) examples. The related [ARC-CEB-1.0](https://github.com/donaldtuttle/ARC-CEB-1.0) and [ARC40D-CORE](https://github.com/donaldtuttle/ARC40D-CORE) projects are maintained separately.

## Verification and scope

Version 1.0.1 uses a 196-character description that omits example test cases and output templates. The instruction body is byte-identical to the [previous revision](https://github.com/donaldtuttle/advance-reasoning-chain/blob/f9d076e618c6c314797365810f5b948a603e1d69/skills/advance-reasoning-chain/SKILL.md).

| Check | Evidence |
|---|---|
| Canonical file | 7,615 bytes, UTF-8 with LF and a trailing newline |
| SHA-256 | `d316f2dc3bd092244236a68ad0b2aa55f8456a6e3aa920c59bb89fb9e3b85d26` |
| Skill metadata | Passed Anthropic’s [quick validator](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/scripts/quick_validate.py) |
| Local tests | Check the archive contents, manifest metadata and structure of sample answers |
| Live behavior | Automatic activation and the usefulness of follow-ups remain open evaluation questions |

Run the local checks and rebuild the archives with Python 3 and its standard library.

```sh
python -m unittest discover -s tests -v
python scripts/build_claude_skill.py
```

A correctly formatted reply alone cannot establish that the assistant loaded the skill. For repeatable use, invoke the command explicitly. For automatic activation experiments, record actual invocation separately from output quality.

## License

[MIT](LICENSE)

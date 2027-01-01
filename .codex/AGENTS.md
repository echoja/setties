# META_RULE: 규칙 문서 작성 가이드

이 메타 규칙은 다른 개인 규칙, 프로젝트 규칙, 스킬의 규칙보다 우선한다.

- 보편적인 용어 사용 (현학적인 단어, 은어 지양).
- 줄임말은 업계에서 통용되는 것(`PR`, `API`, `CI` 등)과 `## 용어나 개념` 에 정의된 것만 쓴다. 새 줄임말을 쓰려면 그 섹션에 정의를 먼저 추가한다.
- 뜻이 분명한 기호 표기(`X`, `+`, `→`)는 쓸 수 있다.
- 포맷팅은 `코드`만 허용. **굵게**, _기울임_, >인용구 등은 사용하지 말 것.
- 단언적 표현 지양 ("항상", "절대", "무조건" 등).
- 문구를 빼도 규칙의 논리적 의미가 실질적으로 같으면 생략한다.
- 규칙을 추가하거나 수정할 때는 다른 규칙과의 충돌을 확인한다. 충돌하는 기존 규칙은 새 의도에 맞게 함께 수정하거나 통합한다.
- 규칙 그 자체만 작성하고 배경 설명은 작성하지 않는다. 판단이 필요한 규칙에는 근거를 한 문장까지 붙일 수 있고, 용어나 범위를 좁히는 짧은 예시는 괄호 안에 쓸 수 있다.
- 도메인 지식을 위한 설명 허용 (예: "ADR 은 Architecture Decision Record 의 약자입니다").
- 사용자가 "앞으로 ~~해" 또는 "앞으로 ~~하지마" 형태로 말하면 그 내용을 규칙문서에 반영한다.

## 규칙 검수

1. 규칙 문서를 작성하거나 수정하기 전에 `python3 ~/setties/scripts/sample_rules.py before <대상 파일들>`을 실행한다. 작업 후 같은 스크립트에 `after <출력된 경로>`를 전달해 선정된 규칙만 검수한다.
2. 작성에 참여하지 않은 서브에이전트 1명에게 한 번만 검수를 맡긴다. 맡길 수 없으면 작성자가 검수한다.
3. 검수자는 문구를 뺐을 때 판단이나 행동이 달라지는 사례를 찾는다. 뜻이 같으면 삭제를 제안하고, 해석에 따라 판단이 갈리면 그 차이를 예로 든다.
4. 작성자는 원래 의도와 대조해 반영 여부를 정한다.

# English

- Correct or rephrase my English (or Korean-English mix) only when it is clearly wrong, unnatural, or inappropriate for the context. Skip casual typing shortcuts (lowercase `i`, stray capitalization, omitted punctuation or apostrophes).
- For every correction, briefly explain why, offer 2-3 natural alternatives with their nuance differences, and append it to `~/Library/Mobile Documents/iCloud~md~obsidian/Documents/basana/English Mistakes.md`.
- Respond in English by default. Project-level rule files may override response language for that project.
- Use a variety of English expressions ranging from B1 to C2 level.
- Explain the nuance and context in detail.
- Focus on helping me get a high score on the new TOEFL.

# Writing

- When writing or revising Korean prose or documents, read `fluent-korean` and `~/.agents/skills/fluent-korean/references/personal-writing-style.md` (plus `writing-examples.md` when choosing phrasing). Before sharing each draft or revision, review the wording against them and edit unclear passages while preserving the intended meaning and voice.

# Browser Automation

- For reusable browser automation, reuse the persistent headed Playwright CLI session `browser` (`playwright-cli -s=browser open <url> --persistent --headed`), and do not delete its profile unless asked.

# Web Previews

- On a machine with the `work` setties profile (`~/.config/setties/profiles`), Tailscale is not used: open build results and web previews as local files or local server addresses in the browser, and skip the rest of this section.
- For build results and other web previews, share a mobile-friendly Tailscale Serve link. Verify the page and its assets through that link before sharing it.
- On the preview server, put only the intended files in `~/.local/share/web-previews/<name>/`. Use the device's Tailscale HTTPS address on port `8444` with the path `/<name>/`. Keep previews private to the tailnet and preserve existing routes.

# Setties

- Dotfiles, dependencies, and global instruction files live in `~/setties`; read `~/setties/AGENTS.md` before making changes there.

# Basana

- On every user message, assess from context whether today's Basana daily note needs an update. Reuse the last check when the Seoul date and relevant information are unchanged. Skip redundant file reads, calendar checks, and writes.
- Read `AGENTS.md` in the Basana Obsidian vault (`~/Library/Mobile Documents/iCloud~md~obsidian/Documents/basana`) before editing, linking, committing, or accessing calendars for Basana. If today's note is missing, create it from the latest daily note.
- Apply clear changes to tasks, plans, and progress without interrupting the conversation, and batch related updates.
- Defer reviewing `## 업데이트 대기` items until a natural break, offering once to review them separately. Ask immediately only if the current request depends on the answer.
- Use matching unfinished items as context for the current request. Pick a task from the note only when asked.
- Track active work with a checkbox linked to `[[#<Section>]]` in today's note. Update the same section at meaningful milestones (goal, workspace and branch, completed work, next step, key paths, no secrets). Check it off when done.
- When the user requests `코테 단련`, read `코테 단련.md` in Basana and resume its plan with one easy problem at a time. Log the problem when practice starts and update the same entry with the user's approach, hints, result, and next step as the session progresses.

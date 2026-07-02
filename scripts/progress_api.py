"""Programmatic API for marking lessons in STUDY_PROGRESS.md

This module exposes `mark_lesson(course_path, lesson_id, student=None, evidence=None, confirm=False)`
which performs the same operations as the CLI but is safe for programmatic invocation.
It ensures only `STUDY_PROGRESS.md` is modified and removes temporary backup on success.
"""
from __future__ import annotations
import datetime
import os
import re
import shutil
from typing import Optional


def _load(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def _save_atomic(path: str, content: str) -> None:
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(content)
    os.replace(tmp, path)


def _parse_topics(progress_text: str):
    lines = progress_text.splitlines()
    topics = []
    cur_topic = None
    cur_lessons = []
    for i, L in enumerate(lines):
        m = re.match(r"###\s+(Tópico\s+\d+:\s+.+)", L)
        if m:
            if cur_topic:
                topics.append((cur_topic, cur_lessons))
            cur_topic = m.group(1).strip()
            cur_lessons = []
            continue
        m2 = re.match(r"- \[([ xX])\]\s+Lição\s+([0-9]+\.[0-9]+)\s+—\s+(.+)", L)
        if m2 and cur_topic:
            status = m2.group(1) in ("x", "X")
            lid = m2.group(2).strip()
            title = m2.group(3).strip()
            cur_lessons.append((status, lid, title, i))
    if cur_topic:
        topics.append((cur_topic, cur_lessons))
    return topics, lines


def _compute_totals(topics):
    total = 0
    completed = 0
    per_topic = {}
    for topic, lessons in topics:
        t_total = len(lessons)
        t_done = sum(1 for s,_,_,_ in lessons if s)
        per_topic[topic] = (t_done, t_total)
        total += t_total
        completed += t_done
    return completed, total, per_topic


class ProgressError(Exception):
    pass


def mark_lesson(course_path: str, lesson_id: str, student: Optional[str]=None, evidence: Optional[str]=None, confirm: bool=True) -> None:
    """Mark a lesson completed in `cursos/<course>/STUDY_PROGRESS.md`.

    - Verifies lesson exists
    - Ensures previous lessons in the same topic are completed
    - Updates only STUDY_PROGRESS.md atomically
    - Creates a temporary backup file and removes it on success

    Raises ProgressError on validation failures.
    """
    progress_path = os.path.join(course_path, "STUDY_PROGRESS.md")
    if not os.path.exists(progress_path):
        raise ProgressError(f"STUDY_PROGRESS.md not found: {progress_path}")

    text = _load(progress_path)
    topics, lines = _parse_topics(text)

    found = False
    for topic, lessons in topics:
        for status, lid, title, idx in lessons:
            if lid == lesson_id:
                found = True
                target = (topic, lessons, status, lid, title, idx)
                break
        if found:
            break
    if not found:
        raise ProgressError(f"Lesson id not found in STUDY_PROGRESS.md: {lesson_id}")

    topic, lessons, status, lid, title, idx = target
    # check previous lessons
    prev_lessons = []
    for s,lid2,title2,i2 in lessons:
        prev_lessons.append((s,lid2,title2,i2))
        if lid2 == lesson_id:
            break
    if any(not s for s,_,_,_ in prev_lessons[:-1]):
        raise ProgressError("Previous lessons in the topic are not completed")
    if status:
        # already done
        return

    if confirm:
        # caller may set confirm=False when programmatic
        pass

    # backup then attempt update; remove backup only on success
    bak = progress_path + ".bak"
    shutil.copyfile(progress_path, bak)
    try:
        # mark the line
        orig_line = lines[idx]
        new_line = re.sub(r"- \[[ xX]?\]", "- [x]", orig_line)
        lines[idx] = new_line

        new_text = "\n".join(lines)
        topics2, _ = _parse_topics(new_text)
        completed_cnt, total_cnt, per_topic = _compute_totals(topics2)

        # update overall progress
        pct = round(completed_cnt / total_cnt * 100) if total_cnt else 0
        new_text = re.sub(r"\|\s\*\*Progresso Geral\*\*\s\|[^|]*\|",
                          f"| **Progresso Geral** | {pct}% ({completed_cnt}/{total_cnt} lições) |",
                          new_text, count=1)

        # update per-topic statuses
        for topic_name, (done, tot) in per_topic.items():
            status_line = f"**Status:** {round(done/tot*100) if tot else 0}% ({done}/{tot} lições)"
            pattern = re.compile(re.escape(topic_name) + r"[\s\S]*?\*\*Status:\*\*[^\n]*", re.MULTILINE)
            m = pattern.search(new_text)
            if m:
                block = m.group(0)
                new_block = re.sub(r"\*\*Status:\*\*[^\n]*", status_line, block, count=1)
                new_text = new_text.replace(block, new_block, 1)

        # update 'Última atualização'
        today = datetime.date.today().isoformat()
        new_text = re.sub(r"\|\s\*\*Última Atualização\*\*\s\|[^|]*\|",
                          f"| **Última Atualização** | {today} |",
                          new_text, count=1)

        # append timeline row
        timeline_header = "## Progress Timeline"
        if timeline_header in new_text:
            note = evidence or ""
            timeline_row = f"| {today} | {topic} | {lid} — {title} | Completed | {note} |"
            new_text = new_text.replace(timeline_header, timeline_header + "\n\n" + timeline_row + "\n\n", 1)

        # atomic save
        _save_atomic(progress_path, new_text)
    except Exception:
        # restore backup on failure
        shutil.copyfile(bak, progress_path)
        raise
    else:
        # success: remove backup
        try:
            os.remove(bak)
        except Exception:
            pass


__all__ = ["mark_lesson", "ProgressError"]

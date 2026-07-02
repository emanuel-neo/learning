#!/usr/bin/env python3
"""CLI wrapper that delegates to `scripts.progress_api.mark_lesson` for programmatic use."""
import argparse
import os
import sys

from scripts.progress_api import mark_lesson, ProgressError


def main():
    p = argparse.ArgumentParser()
    p.add_argument("course_path", help="Course folder path, e.g. cursos/unity")
    p.add_argument("lesson_id", help="Lesson id, e.g. 1.1")
    p.add_argument("--student", help="Student name", default=None)
    p.add_argument("--evidence", help="Optional evidence text", default=None)
    p.add_argument("--yes", help="Skip confirmation", action="store_true")
    args = p.parse_args()

    try:
        mark_lesson(args.course_path, args.lesson_id, student=args.student, evidence=args.evidence, confirm=not args.yes)
    except ProgressError as e:
        print("Error:", e)
        sys.exit(1)
    except Exception as e:
        print("Unexpected error:", e)
        sys.exit(2)


if __name__ == "__main__":
    main()

# Study Plan: Go Language

**Created:** 2026-07-02  
**Student Level:** Beginner  
**Content Depth:** Core  
**Final Goal:** Become capable of developing backend services using Go

---

## Overview

This plan guides a beginner from zero to backend service development with Go. It covers language fundamentals, core data structures, and the patterns needed to build production-ready HTTP services.

---

## Prerequisites

- Basic programming knowledge (any language)
- Familiarity with command line
- Text editor or IDE installed

---

## Topic Structure

### Topic 1: Fundamentals

**Explanation:** Maps how Go is organized and why it exists, so later lessons can move from language → workspace → first program → types without teaching those lessons here.

**Importance:** High

**Lessons:**
1. What is Go — Understand Go's philosophy and use cases
2. Installing Go — Set up the development environment
3. Workspace and Modules — Learn project structure conventions
4. Hello World — Write and run your first Go program
5. Variables — Declare and use variables
6. Constants — Understand immutable values
7. Basic Types — Learn int, string, bool, float types

### Topic 2: Control Flow

**Explanation:** Connects conditionals and loops as the decision-and-repetition layer that sits on Fundamentals and feeds Functions.

**Importance:** High

**Lessons:**
1. if / else — Conditional execution
2. switch — Multi-way branching
3. for loops — Iteration patterns
4. range — Iterating over collections

### Topic 3: Functions

**Explanation:** Groups reusable behavior after control flow: declare, return, vary arguments, then closures.

**Importance:** High

**Lessons:**
1. Function declaration — Define and call functions
2. Multiple returns — Return multiple values
3. Variadic functions — Accept variable arguments
4. Anonymous functions — Define functions inline
5. Closures — Functions that capture variables

### Topic 4: Structs

**Explanation:** Moves from functions to data-with-behavior: structs, methods, receivers, then constructors.

**Importance:** High

**Lessons:**
1. Structs — Define custom data types
2. Methods — Attach functions to types
3. Receivers — Pointer vs value receivers
4. Constructors — Initialize structs properly

### Topic 5: Interfaces

**Explanation:** Closes the path by treating structs as implementations of contracts: basics, composition, then dependency inversion.

**Importance:** Medium

**Lessons:**
1. Interface basics — Define contracts
2. Interface composition — Combine interfaces
3. Dependency inversion — Write flexible code

---

## Learning Path

| Phase | Topics | Lesson Count | Estimated Duration |
|-------|--------|-------------|-------------------|
| Phase 1 | Fundamentals | 7 | 14 hours |
| Phase 2 | Control Flow | 4 | 8 hours |
| Phase 3 | Functions | 5 | 10 hours |
| Phase 4 | Structs | 4 | 8 hours |
| Phase 5 | Interfaces | 3 | 6 hours |
| **Total** | 5 | **23** | **46 hours** |

---

## Student Preferences

- Practical examples first
- Small lessons (40-60 min each)
- Exercises after every lesson
- Build mini-projects at phase ends

---

## Notes

- Content depth: Core — working competence for typical backend tasks, not exhaustive language mastery. Teaching delivery: full lesson structure, with Edge Cases, Common Mistakes, and Best Practices kept short
- No concurrency or HTTP topics in this plan (advanced follow-up)
- Focus on language fundamentals only
- Projects: Build a CLI calculator (Phase 2), Todo manager (Phase 4)
- Scope: Does NOT include goroutines, channels, or web frameworks

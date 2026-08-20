# Learning Planner — Examples

This document shows how to structure topics and lessons for different subjects.

---

## Example 1: Go Programming Language

### Subject
Go (Golang)

### Student Level
Beginner (some experience with other languages)

### Content Depth
Core

### Final Goal
Professional work — backend services

### Topics
1. **Fundamentals** — Core concepts, concurrency model, why Go exists
2. **Language Syntax** — Types, variables, constants, control flow
3. **Functions & Packages** — Modularity, error handling patterns
4. **Goroutines & Channels** — Concurrency primitives
5. **Testing & Tooling** — Testing, profiling, deployment
6. **Building Projects** — REST APIs, CLI tools, production patterns

### Lessons per Topic

**Fundamentals (6 lessons):**
- What is Go and when to use it
- Installing Go and workspace setup
- Project structure conventions
- Hello World and first program
- Variables and types introduction
- Constants and enums

**Language Syntax (8 lessons):**
- Variables and basic types
- Type system and type conversions
- Constants and iota
- Control flow (if/else)
- switch statements
- for loops
- range iteration
- Error handling basics

**Functions & Packages (7 lessons):**
- Function declaration and parameters
- Return values and multiple returns
- Error handling patterns
- Packages and imports
- Exporting symbols
- Package organization
- Documentation

---

## Example 2: React (Frontend)

### Subject
React

### Student Level
Intermediate (JavaScript + HTML/CSS fundamentals)

### Content Depth
Core

### Final Goal
Build a project (e-commerce site)

### Topics
1. **Fundamentals** — JSX, components, virtual DOM
2. **Hooks** — useState, useEffect, custom hooks
3. **State Management** — Props drilling vs Context vs Redux
4. **Performance** — Memoization, code splitting, lazy loading
5. **Ecosystem** — Routing, HTTP clients, form libraries
6. **Project Work** — Build e-commerce storefront

### Lessons per Topic

**Fundamentals (5 lessons):**
- What is React and component thinking
- JSX syntax and transpilation
- Functional components vs class components
- Props and component composition
- Rendering lists and conditional rendering

**Hooks (6 lessons):**
- useState basics
- useEffect and lifecycle
- useContext for props drilling
- useReducer for complex state
- Custom hooks
- Common patterns

**State Management (5 lessons):**
- Props vs state
- Context API
- When to use Redux
- Redux basics
- Redux for e-commerce cart

---

## Example 3: Data Science (Python)

### Subject
Data Science with Python

### Student Level
Basic (Python fundamentals, high school statistics)

### Content Depth
Deep

### Final Goal
Professional work + certification

### Topics
1. **Tools & Setup** — Anaconda, Jupyter, libraries (NumPy, Pandas)
2. **Data Manipulation** — Cleaning, transformation, aggregation
3. **Exploratory Data Analysis** — Visualization, statistics
4. **Machine Learning Basics** — Supervised learning, train/test split
5. **Common Algorithms** — Linear regression, classification, clustering
6. **Real Projects** — Kaggle competition, business problem

### Lessons per Topic

**Tools & Setup (5 lessons):**
- Installing Anaconda and Jupyter
- NumPy arrays and operations
- Pandas DataFrames basics
- Matplotlib and Seaborn visualization
- Jupyter notebook best practices

**Data Manipulation (6 lessons):**
- Loading data from CSV/JSON
- Data cleaning (missing values, outliers)
- Merging and joining datasets
- Grouping and aggregation
- Feature engineering
- Data validation

---

## Common Mistakes to Avoid

### ❌ Creating too many topics
- Results in scattered focus
- Typically 4-7 topics is right
- If you have 10+, consolidate

### ❌ Making lessons too large
- "Introduction to Functions" is too big
- Break into: function basics, parameters, return values, scoping
- One lesson ≈ 30-60 min of focused study

### ❌ Skipping the beginner level assessment
- "Beginner" is too vague
- Ask: What background do they have?
- Previous languages? Projects? Certifications?

### ❌ Skipping content depth (Step 5)
- Jumping from lessons straight to final approval
- Ask: Overview, Core, or Deep?
- Adjust merge/split before approval
- Depth also controls how the professor delivers each lesson (short variant vs full sections)

### ❌ Not validating the plan
- The student discovers missing topics during learning
- Results in plan rewrites mid-stream
- Spend extra time upfront in Steps 3–5

### ❌ Creating the final plan too early
- Never generate until Step 6 approval
- Prevents rework and maintains document stability

### ❌ Combining plan and progress in one document
- Makes it hard to reference the original plan
- Progress updates pollute curriculum structure
- Keep them separate: study_plan.md (immutable) and study_progress.md (mutable)

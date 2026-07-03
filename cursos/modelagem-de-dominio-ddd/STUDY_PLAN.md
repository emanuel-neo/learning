# Domain Modeling and Domain-Driven Design — Study Plan

> Course: Modelagem de Domínio e Domain-Driven Design

## Course Metadata
- Subject: Domain Modeling and Domain-Driven Design
- Student level: Beginner
- Final goal: Professional
- Course folder: `cursos/modelagem-de-dominio-ddd/`
- Language for artifacts: English

## Overview
This study plan defines the curriculum for learning domain modeling and Domain-Driven Design (DDD). The plan is immutable: it contains topics, lessons and scope boundaries. Use the separate `STUDY_PROGRESS.md` to track progress.

## Scope and Boundaries
- Focus on conceptual modeling, DDD strategic patterns, and mapping models to code.
- No exhaustive technology-specific tutorials; persistence and infrastructure are covered only as they relate to maintaining domain integrity.

## High-level Topics
The curriculum is organized into the following modules (topics). Each module lists lessons (titles, short descriptions and learning objectives).

---

### Module 1 — Modeling Mindset
- Importance: High

- Lesson: Domain Fundamentals
  - Description: Define what a domain is and why it matters for software design.
  - Objective: Understand the concept of domain and its relevance to modelling.

- Lesson: Domain Modeling Overview
  - Description: Introduce domain modeling and its role in bridging business and software.
  - Objective: Explain what domain modeling achieves.

- Lesson: Developer as Analyst
  - Description: Explore the developer's role in eliciting and shaping domain knowledge.
  - Objective: Recognize analytical responsibilities of developers.

- Lesson: Explicit vs Implicit Knowledge
  - Description: Differentiate between documented knowledge and tacit assumptions.
  - Objective: Identify implicit knowledge and make it explicit.

- Lesson: How Experts See the Business
  - Description: Learn techniques to perceive domain from domain experts' perspectives.
  - Objective: Interpret expert mental models to inform modeling.

- Lesson: Model Evolution Cycle
  - Description: Study how models evolve over time in response to feedback and change.
  - Objective: Describe iterative refinement of domain models.

- Lesson: Common Modeling Mistakes
  - Description: Review frequent errors and anti-patterns in domain modeling.
  - Objective: Avoid typical modeling pitfalls.

---

### Module 2 — Knowledge Crunching
- Importance: High

- Lesson: What is Knowledge Crunching
  - Description: Define the practice of converting raw domain information into formal concepts.
  - Objective: Understand the overall Knowledge Crunching process.

- Lesson: Conducting Interviews
  - Description: Techniques for effective interviews with domain experts and stakeholders.
  - Objective: Plan and run interviews that surface meaningful domain knowledge.

- Lesson: Asking the Right Questions
  - Description: Question strategies that reveal structure, intent, and constraints.
  - Objective: Formulate questions to discover key domain concepts.

- Lesson: Discovering Concepts
  - Description: Methods to extract candidate concepts from conversations and artifacts.
  - Objective: Identify and list relevant domain concepts.

- Lesson: Finding the Ubiquitous Language
  - Description: Techniques to surface and formalize the shared language of the domain.
  - Objective: Capture terms and meanings used by domain experts.

- Lesson: Identifying Ambiguities
  - Description: Spot ambiguous terms and conflicting meanings in discovered knowledge.
  - Objective: Detect and document ambiguities to resolve later.

- Lesson: Refining Concepts
  - Description: Iterative techniques to sharpen and clarify concept definitions.
  - Objective: Produce clearer, testable concept definitions.

- Lesson: Validating the Model
  - Description: Ways to check concepts with experts and use feedback to improve the model.
  - Objective: Validate model assumptions via quick feedback loops.

---

### Module 3 — Concept Analysis
- Importance: High

- Lesson: Anatomy of a Concept
  - Description: Break down a concept into name, responsibilities, behavior, state and constraints.
  - Objective: Analyze a concept’s structure systematically.

- Lesson: Core vs Peripheral Concepts
  - Description: Distinguish central domain concepts from supporting ones.
  - Objective: Prioritize concepts by domain importance.

- Lesson: Discovering Responsibilities
  - Description: Techniques to find what a concept should be responsible for.
  - Objective: Assign clear responsibilities to concepts.

- Lesson: Discovering Behaviors
  - Description: Identify actions and operations tied to a concept.
  - Objective: Document behavior that belongs to each concept.

- Lesson: Discovering States
  - Description: Find and model the state aspects of concepts.
  - Objective: Map lifecycle states and relevant attributes.

- Lesson: Discovering Invariants
  - Description: Determine rules and conditions that must always hold.
  - Objective: List invariants for each concept.

- Lesson: Discovering Relationships
  - Description: Uncover how concepts relate and interact.
  - Objective: Model associations and dependencies.

- Lesson: When to Split a Concept
  - Description: Heuristics and signals indicating a concept should be divided.
  - Objective: Decide when to decompose concepts.

- Lesson: When to Merge Concepts
  - Description: Criteria for combining concepts to reduce complexity.
  - Objective: Identify opportunities to merge safely.

- Lesson: Analysis Heuristics
  - Description: Practical rules of thumb to guide concept analysis.
  - Objective: Apply heuristics to speed concept decisions.

---

### Module 4 — Object-Oriented Analysis (OOA)
- Importance: Medium-High

- Lesson: OOA Principles
  - Description: Core ideas of Object-Oriented Analysis applied to domain concepts.
  - Objective: Map domain concepts to object-oriented structures.

- Lesson: CRC Cards
  - Description: Use Class-Responsibility-Collaborator cards to explore design options.
  - Objective: Create CRC cards for key domain concepts.

- Lesson: Responsibility-Driven Design
  - Description: Focus on responsibilities as primary design drivers.
  - Objective: Design classes around responsibilities.

- Lesson: Information Expert
  - Description: Assign responsibilities to the class that has the information.
  - Objective: Apply the Information Expert heuristic.

- Lesson: Low Coupling
  - Description: Strategies to reduce coupling between domain elements.
  - Objective: Identify and lower coupling in designs.

- Lesson: High Cohesion
  - Description: Keep related behavior and data together.
  - Objective: Increase cohesion in modeled classes.

- Lesson: Creator Pattern
  - Description: Decide which class should create instances of others.
  - Objective: Apply Creator to factory decisions.

- Lesson: Controller Pattern
  - Description: Use controllers to coordinate use cases and interactions.
  - Objective: Model controllers for application workflows.

- Lesson: Polymorphism
  - Description: Use polymorphism to simplify conditional logic and variability.
  - Objective: Replace conditionals with polymorphic designs.

- Lesson: Pure Fabrication
  - Description: Create helper classes when no domain object should own responsibility.
  - Objective: Know when to introduce non-domain objects.

- Lesson: Indirection
  - Description: Use indirection to decouple collaborators.
  - Objective: Apply indirection to reduce direct dependencies.

- Lesson: Protected Variations
  - Description: Encapsulate points of change behind stable interfaces.
  - Objective: Design for change using protected variations.

---

### Module 5 — Discovering Domain Objects
- Importance: High

- Lesson: Entities
  - Description: Identify entities with identity and lifecycle.
  - Objective: Recognize and model entities.

- Lesson: Value Objects
  - Description: Identify immutable value objects and their semantics.
  - Objective: Model value objects correctly.

- Lesson: Aggregates
  - Description: Group related objects into consistency boundaries.
  - Objective: Define aggregates for transactional consistency.

- Lesson: Aggregate Root
  - Description: Choose roots that define aggregate boundaries and invariants.
  - Objective: Select appropriate aggregate roots.

- Lesson: Domain Services
  - Description: Model operations that don’t belong to a single entity.
  - Objective: Identify and design domain services.

- Lesson: Policies
  - Description: Represent business rules that coordinate behavior across concepts.
  - Objective: Capture policy-driven decisions.

- Lesson: Specifications
  - Description: Encapsulate business rules as reusable predicates.
  - Objective: Implement specifications for queries/validation.

- Lesson: Factories
  - Description: Encapsulate complex creation logic for domain objects.
  - Objective: Design factories for aggregate creation.

- Lesson: Domain Events
  - Description: Represent important domain occurrences as events.
  - Objective: Model and emit domain events.

- Lesson: Repositories
  - Description: Abstract persistence behind collection-like interfaces.
  - Objective: Design repositories for aggregate access.

- Lesson: Snapshots
  - Description: Use snapshots to optimize reconstruction of aggregates.
  - Objective: Apply snapshots when needed for performance.

- Lesson: Catalogs
  - Description: Model static or semi-static reference data sets.
  - Objective: Design catalogs for lookup data.

---

### Module 6 — Rule Modeling
- Importance: High

- Lesson: Explicit Rules
  - Description: Model rules explicitly stated in the domain.
  - Objective: Capture explicit business rules.

- Lesson: Implicit Rules
  - Description: Discover rules implied by behavior or context.
  - Objective: Surface and document implicit rules.

- Lesson: Edge Cases
  - Description: Identify and design for uncommon but important scenarios.
  - Objective: Prepare models to handle edge cases.

- Lesson: Exceptions
  - Description: Define exceptional flows and how they affect the model.
  - Objective: Model exception handling in domain logic.

- Lesson: Validations
  - Description: Distinguish domain validations from technical checks.
  - Objective: Place validations in the correct model layer.

- Lesson: Pre-conditions
  - Description: Specify conditions that must hold before operations.
  - Objective: Define and enforce pre-conditions.

- Lesson: Post-conditions
  - Description: Specify expected results after operations.
  - Objective: Define post-conditions to verify outcomes.

- Lesson: Consistency
  - Description: Model consistency requirements and boundaries.
  - Objective: Ensure model invariants are preserved.

- Lesson: Invariants
  - Description: Capture permanent constraints within aggregates.
  - Objective: Encode invariants into the model.

- Lesson: Temporal Rules
  - Description: Model rules that depend on time or sequences.
  - Objective: Represent temporal constraints correctly.

---

### Module 7 — Events
- Importance: Medium-High

- Lesson: Event Storming
  - Description: Use Event Storming to explore domain processes collaboratively.
  - Objective: Facilitate discovery with Event Storming.

- Lesson: Events
  - Description: Model domain events and their significance.
  - Objective: Create clear event definitions.

- Lesson: Commands
  - Description: Differentiate commands from events and model intents.
  - Objective: Model command semantics and validation.

- Lesson: Actors
  - Description: Identify who issues commands and performs actions.
  - Objective: Map actors to responsibilities.

- Lesson: Policies in Eventing
  - Description: Model policies that react to events.
  - Objective: Implement event-driven policy boundaries.

- Lesson: Process Managers
  - Description: Coordinate long-running processes across events.
  - Objective: Design process managers for multi-step workflows.

- Lesson: Sagas
  - Description: Handle distributed transactions and compensations via sagas.
  - Objective: Model saga flows and compensations.

- Lesson: Domain Timeline
  - Description: Arrange events in chronological views to understand flows.
  - Objective: Build timelines to analyze domain behavior over time.

---

### Module 8 — States
- Importance: Medium

- Lesson: States
  - Description: Identify meaningful states for domain entities.
  - Objective: Enumerate and describe states.

- Lesson: State Machines
  - Description: Use state machines to model valid transitions and guards.
  - Objective: Model lifecycle as state machines when appropriate.

- Lesson: Lifecycle Modeling
  - Description: Understand full lifecycle from creation to retirement.
  - Objective: Capture lifecycle events and transitions.

- Lesson: Transitions
  - Description: Define allowed transitions and triggering conditions.
  - Objective: Specify transition rules and guards.

- Lesson: Invalid States
  - Description: Detect and prevent invalid or impossible states.
  - Objective: Enforce state validity.

- Lesson: Rules by State
  - Description: Associate different rules and behavior per state.
  - Objective: Implement state-specific rules.

---

### Module 9 — Relationships
- Importance: Medium

- Lesson: Association
  - Description: Model simple associations between concepts.
  - Objective: Represent associations accurately.

- Lesson: Aggregation
  - Description: Model weaker ownership relations.
  - Objective: Use aggregation where appropriate.

- Lesson: Composition
  - Description: Model strong ownership and lifecycles tied to parents.
  - Objective: Apply composition semantics.

- Lesson: Dependency
  - Description: Identify and reduce dependencies between concepts.
  - Objective: Manage dependencies to lower coupling.

- Lesson: Navigation
  - Description: Decide how objects navigate relations in the model.
  - Objective: Design navigability for clarity and performance.

- Lesson: Cardinality
  - Description: Model multiplicity and constraints on relationships.
  - Objective: Specify correct cardinalities.

- Lesson: Ownership
  - Description: Define object ownership and authority.
  - Objective: Assign ownership for consistency decisions.

- Lesson: Boundaries
  - Description: Use context and module boundaries to limit relationship scope.
  - Objective: Enforce boundaries to protect model integrity.

---

### Module 10 — Strategic DDD
- Importance: High

- Lesson: Subdomains
  - Description: Identify and classify subdomains in a large system.
  - Objective: Map subdomains and their responsibilities.

- Lesson: Core Domain
  - Description: Find the most valuable domain area to focus on.
  - Objective: Prioritize the core domain.

- Lesson: Supporting Domain
  - Description: Identify domains that support but are not central.
  - Objective: Distinguish supporting concerns.

- Lesson: Generic Domain
  - Description: Recognize generic or commodity domains to outsource or reuse.
  - Objective: Treat generic domains differently from core.

- Lesson: Bounded Contexts
  - Description: Define clear context boundaries for models and language.
  - Objective: Create bounded context definitions.

- Lesson: Context Mapping
  - Description: Map relationships between bounded contexts and integrations.
  - Objective: Produce a context map for the system.

- Lesson: Shared Kernel
  - Description: Model shared code and collaboration strategies between teams.
  - Objective: Decide when to share a kernel.

- Lesson: Anti-Corruption Layer (ACL)
  - Description: Use ACL to protect models from external models.
  - Objective: Design ACLs for safe integration.

- Lesson: Open Host Service
  - Description: Provide stable integration points for other contexts.
  - Objective: Define Open Host Services.

- Lesson: Published Language
  - Description: Agree on a published language for integration messages.
  - Objective: Specify a published language for contracts.

- Lesson: Customer-Supplier
  - Description: Model team interactions and responsibilities across contexts.
  - Objective: Apply customer-supplier relationships in mapping.

---

### Module 11 — Model Architecture
- Importance: Medium-High

- Lesson: Boundaries
  - Description: Define module and context boundaries for the model.
  - Objective: Set clear implementation boundaries.

- Lesson: Cohesion
  - Description: Promote cohesion within domain modules.
  - Objective: Measure and improve cohesion.

- Lesson: Coupling
  - Description: Identify coupling sources and strategies to reduce them.
  - Objective: Lower harmful coupling.

- Lesson: Consistency
  - Description: Decide on consistency models and boundaries.
  - Objective: Choose consistency levels for aggregates.

- Lesson: Transactions
  - Description: Model transactional boundaries and strategies.
  - Objective: Design transactions to preserve invariants.

- Lesson: Concurrency
  - Description: Address concurrent access and conflict resolution.
  - Objective: Apply concurrency controls in the model.

- Lesson: Versioning
  - Description: Handle model and data versioning for evolution.
  - Objective: Plan versioning strategies.

- Lesson: Evolution
  - Description: Prepare the model for future change and growth.
  - Objective: Design for evolvability.

---

### Module 12 — Advanced Modeling
- Importance: Medium

- Lesson: Discovering Hidden Objects
  - Description: Techniques to find objects not obvious at first glance.
  - Objective: Reveal latent domain objects.

- Lesson: Anemic vs Rich Domain Models
  - Description: Compare anemic and rich models and their trade-offs.
  - Objective: Choose appropriate modeling richness.

- Lesson: Large Aggregates
  - Description: Problems and strategies around big aggregates.
  - Objective: Manage large aggregates effectively.

- Lesson: Small Aggregates
  - Description: Benefits and trade-offs of fine-grained aggregates.
  - Objective: Design small, focused aggregates.

- Lesson: Over-Modeling
  - Description: Recognize and avoid excessive modeling complexity.
  - Objective: Prevent over-engineering.

- Lesson: Under-Modeling
  - Description: Detect when the model is too simple to capture domain needs.
  - Objective: Address under-modeling risks.

- Lesson: Model Refactoring
  - Description: Techniques to refactor models safely.
  - Objective: Apply refactoring to evolve design.

- Lesson: Evans' Heuristics
  - Description: Apply Eric Evans’ pragmatic rules for modeling.
  - Objective: Use Evans' heuristics in practice.

- Lesson: Vernon’s Heuristics
  - Description: Use Vaughn Vernon’s patterns and recommendations.
  - Objective: Apply Vernon’s guidance.

- Lesson: Fowler’s Heuristics
  - Description: Leverage Martin Fowler’s refactoring and modeling advice.
  - Objective: Use Fowler’s heuristics to improve models.

---

### Module 13 — From Modeling to Code
- Importance: High

- Lesson: Package Organization
  - Description: Structure codebases by context and responsibility.
  - Objective: Organize packages to reflect the model.

- Lesson: Organizing by Context
  - Description: Place code according to bounded contexts.
  - Objective: Align code structure with contexts.

- Lesson: Use Cases
  - Description: Map domain capabilities to use case implementations.
  - Objective: Implement clear application use cases.

- Lesson: Repositories (Implementation)
  - Description: Implement repository patterns and interfaces.
  - Objective: Create repositories aligned with aggregates.

- Lesson: Persistence Strategies
  - Description: Choose persistence approaches for domain needs.
  - Objective: Select and justify persistence strategies.

- Lesson: ORM Mapping
  - Description: Map domain models to ORM entities without leaking patterns.
  - Objective: Keep persistence concerns separate from domain logic.

- Lesson: Application Services
  - Description: Implement services that orchestrate domain actions.
  - Objective: Design thin application services.

- Lesson: Infrastructure Concerns
  - Description: Isolate infra from domain code and define integration points.
  - Objective: Protect domain from infrastructure coupling.

- Lesson: Domain Testing
  - Description: Test domain behavior with focused unit and specification tests.
  - Objective: Build robust tests for domain rules.

---

### Module 14 — Case Studies
- Importance: Medium-High

- Lesson: E-commerce Case
  - Description: Apply discovery and modeling techniques to an e-commerce domain.
  - Objective: Model core e-commerce concepts and flows.

- Lesson: Banking Case
  - Description: Model financial domain concepts and invariants.
  - Objective: Handle money, transactions, and consistency.

- Lesson: Hospital System Case
  - Description: Model clinical workflows, privacy, and safety constraints.
  - Objective: Address domain-specific regulatory concerns.

- Lesson: ERP Case
  - Description: Model complex business processes and modules in ERP systems.
  - Objective: Tackle integration and domain complexity.

- Lesson: Game Engine Case
  - Description: Model game domain elements (entities, physics, rules).
  - Objective: Translate gameplay requirements into domain models.

- Lesson: Card Engine Case
  - Description: Model card-game mechanics, rules and state transitions.
  - Objective: Represent game logic and fairness constraints.

- Lesson: Reservation System Case
  - Description: Model availability, booking and conflict resolution.
  - Objective: Handle temporal and concurrency issues.

- Lesson: Marketplace Case
  - Description: Model multi-actor marketplaces and contracts.
  - Objective: Manage complex interactions and settlements.

- Lesson: LMS Case
  - Description: Model learning flows, enrollments and progress.
  - Objective: Represent learning domain entities and workflows.

- Lesson: Social Network Case
  - Description: Model social interactions, privacy and scaling concerns.
  - Objective: Address social graph and privacy constraints.

---

### Module 15 — Capstone Project
- Importance: High

- Lesson: Domain Discovery
  - Description: Conduct domain discovery end-to-end for a chosen case.
  - Objective: Produce discovery artifacts (interview notes, concepts).

- Lesson: Interviews and Ubiquitous Language
  - Description: Run interviews and capture ubiquitous language artifacts.
  - Objective: Produce a language glossary and concept map.

- Lesson: Event Storming Session
  - Description: Facilitate an event storming workshop for the project.
  - Objective: Generate a timeline of domain events and hotspots.

- Lesson: Concept Catalog
  - Description: Produce a catalog of discovered concepts and classifications.
  - Objective: Provide a vetted concept inventory.

- Lesson: Entities, VOs and Aggregates
  - Description: Identify and document entities, value objects and aggregates.
  - Objective: Produce model diagrams and definitions.

- Lesson: Services and Policies
  - Description: Model domain services, policies and specifications.
  - Objective: Define cross-cutting domain behaviors.

- Lesson: Events and Integration
  - Description: Design domain events and integration contracts.
  - Objective: Create event definitions and integration notes.

- Lesson: Domain Organization
  - Description: Arrange bounded contexts, modules and ownership.
  - Objective: Provide a context map and module plan.

- Lesson: Architecture and Implementation
  - Description: Implement a minimal working slice aligned with the model.
  - Objective: Deliver a working prototype preserving domain integrity.

- Lesson: Tests and Evolution
  - Description: Write domain tests and plan model evolution paths.
  - Objective: Ensure correctness and future maintainability.

- Lesson: Retrospective and Lessons
  - Description: Review what was learned and plan next steps.
  - Objective: Capture lessons and improvement actions.

---

## Student Preferences and Notes
- Language: Portuguese chat; artifacts in English.
- No schedule requested.

## How to use this plan
- Follow lessons in module order for conceptual buildup; skip to strategic or code modules later as needed.
- Keep `STUDY_PLAN.md` immutable; use `STUDY_PROGRESS.md` to mark completed lessons and notes.

---

*Generated by the learning-planner workflow.*

  - Description: Find the most valuable domain area to focus on.
  - Objective: Prioritize the core domain.

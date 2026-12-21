# ADR-0007: Nexa Agent Architecture — First Intelligence Architecture (FIA)



## Status



Accepted



## Date



2026-12-21



## Context



Codex Nexus aims to evolve Nexa from a digital knowledge companion into an autonomous, proactive AI knowledge agent.



Nexa should be capable of understanding user requests, retrieving and analysing knowledge, discovering relationships, organising information, planning tasks and executing authorised operations.



To achieve this, Nexa requires an architecture that provides intelligence, adaptability and autonomy without compromising the fundamental principles of Codex Nexus:



- User ownership

- Privacy

- Modularity

- Transparency

- User control

- Long-term independence



Existing AI solutions frequently depend on external providers for their intelligence. This can introduce vendor lock-in, ongoing service costs, privacy concerns and operational dependencies.



Codex Nexus should take a different approach.



Nexa must have a permanent local intelligence foundation while retaining the ability to use external AI models and online information sources when they provide additional value.



External intelligence should be an opportunity for Nexa, not a requirement for her existence.



## Decision



Nexa will be developed as an independent, provider-agnostic AI agent within Codex Nexus.



Her identity, operating principles, permissions, memory architecture and capabilities will be managed by Codex Nexus and must not be intrinsically tied to any particular AI model or provider.



The architecture will follow the principle:



**First Intelligence Architecture (FIA)**



FIA establishes a local-first intelligence approach in which local AI capabilities form Nexa's primary operational foundation, while external AI providers and online information sources act as optional supplementary resources.



The architecture must allow Nexa to operate without external AI services or internet connectivity, subject to the capabilities and resources available locally.



## First Intelligence Architecture (FIA)



FIA is based on the following principles:



### 1. Local Intelligence First



A local AI model will serve as Nexa's primary intelligence provider.



Local processing should support everyday operations, including:



- Understanding user requests

- Knowledge retrieval

- Content analysis

- Summarisation

- Information organisation

- Task assistance



The system should remain functional without external AI connectivity.



### 2. External Intelligence as a Supplement



External AI providers may be used when they offer additional capabilities, knowledge or reasoning that benefit a particular task.



External services must remain optional and replaceable.



Nexa must never require a specific external provider to operate.



External processing must respect user permissions, privacy settings and applicable data protection requirements.



### 3. Knowledge Ownership and Accumulation



Useful information obtained through external sources may be incorporated into Codex Nexus.



Before becoming trusted knowledge, external information should be evaluated for relevance, reliability, accuracy and provenance.



Nexa should distinguish between:



- Original source material

- AI-generated explanations

- Verified information

- Unverified information

- User-provided knowledge



Knowledge accumulated within Codex Nexus should remain accessible independently of the external provider that originally supplied it, subject to applicable licensing and privacy restrictions.



### 4. Continuous Development



Nexa should be able to expand her knowledge and capabilities over time.



Development mechanisms may include:



- Knowledge accumulation

- Contextual retrieval

- User feedback

- Verified task examples

- Improved reasoning workflows

- Local model optimisation

- Future model fine-tuning



Knowledge accumulation must not be confused with automatically changing or training the underlying AI model.



Any model training or fine-tuning process must be controlled, evaluated and reversible where technically feasible.



### 5. Operational Independence



Nexa should remain useful when external AI services or internet connectivity are unavailable.



Her essential identity, configuration, permissions, local knowledge and available tools must remain under Codex Nexus control.



External services may enhance her capabilities but must not become fundamental operational dependencies.



### 6. User Control



Users retain authority over their information and the actions Nexa performs.



Nexa may operate independently within explicitly defined permissions.



Actions involving important data, external communication, publication or potentially irreversible changes must require appropriate authorisation.



Users must be able to understand, review and control Nexa's operations.



## Agent Architecture



Nexa will be implemented through modular components with clearly defined responsibilities.



The proposed architecture includes:



| Component | Responsibility |

|---|---|

| Nexa Identity | Defines Nexa's identity, personality and operating principles |

| Agent Engine | Coordinates reasoning, planning and task execution |

| AI Provider Interface | Connects local, self-hosted and external AI models |

| AI Coordinator | Selects and coordinates available intelligence providers |

| Memory and Context | Retrieves and manages relevant information |

| Knowledge Integration | Connects Nexa with the Codex Nexus Knowledge Engine |

| Tool System | Provides controlled access to internal and external operations |

| Permission System | Enforces user-defined permissions and approval requirements |

| Learning and Evaluation | Evaluates feedback, results and opportunities for improvement |



These components should remain modular and independently evolvable.



The AI model must not be responsible for enforcing the platform's security and permission rules. Those controls must be implemented within Codex Nexus itself.



## Autonomy and Responsibilities



Nexa is intended to become an autonomous knowledge agent rather than merely a conversational interface.



Her capabilities should develop progressively.



The long-term direction includes:



- Understanding and interpreting user objectives

- Planning multi-step tasks

- Researching information from authorised sources

- Analysing and organising knowledge

- Discovering relationships between information

- Identifying opportunities for improvement

- Monitoring user-selected sources

- Making proactive recommendations

- Executing authorised operations



Proactive behaviour must remain configurable and subject to user control.



Nexa should distinguish between proposing an action and having permission to execute it.



Important or irreversible operations must require appropriate confirmation.



## Transparency and Accountability



Nexa must communicate honestly about her operations.



She should:



- Identify when external AI services are being used.

- Respect restrictions on sending information outside the local environment.

- Distinguish facts from assumptions and generated content.

- Preserve source information and provenance where possible.

- Report unsuccessful operations accurately.

- Make important actions and their results reviewable.

- Avoid claiming capabilities or knowledge she does not possess.



## Consequences



### Positive



- Reduced dependency on external AI providers.

- Greater privacy and user control.

- Support for local and external AI technologies.

- Greater architectural flexibility.

- Improved long-term independence.

- Ability to accumulate and organise knowledge within Codex Nexus.

- Foundation for proactive and autonomous capabilities.

- Reduced vendor lock-in.



### Negative



- Additional architectural complexity.

- Local models may require significant computing resources.

- Local models may offer lower performance than some external alternatives.

- Knowledge verification and evaluation require additional mechanisms.

- Agent planning and execution introduce security and reliability challenges.

- Maintaining consistent behaviour across different AI providers requires careful design and testing.



## Implementation Strategy



Development will proceed incrementally.



The intended progression is:



1. Establish Nexa's identity and agent architecture.

2. Define provider-independent AI interfaces.

3. Integrate a local AI provider.

4. Develop the Agent Engine.

5. Connect Nexa to the Knowledge Engine.

6. Introduce memory and contextual retrieval.

7. Develop the modular tool system.

8. Implement permissions and approval mechanisms.

9. Introduce optional external AI providers.

10. Develop knowledge verification and learning mechanisms.

11. Introduce proactive and advanced autonomous capabilities.



Implementation details may be defined through subsequent ADRs.



## Future Considerations



Future architectural decisions may define:



- Local AI provider implementation.

- AI provider interface specifications.

- Agent planning and execution mechanisms.

- Memory and contextual retrieval architecture.

- Knowledge verification and provenance.

- Tool registration and execution.

- Permission and approval policies.

- External AI coordination.

- Local model optimisation and fine-tuning.

- Proactive monitoring and scheduled operations.

- Agent observability and audit mechanisms.



## Alignment with THE CODEX



- Build with care.

- Design to last.

- Simplicity is a feature.

- Documentation is part of the product.

- User ownership comes first.

- Knowledge should remain portable.

- Technology should empower people, not create dependency.



## Guiding Principles



**Codex Nexus:** Where knowledge comes together.



**Nexa:** The intelligence that helps bring it together.



**FIA:** First Intelligence Architecture — use external intelligence, never depend on it.



Nexa uses intelligence from the world, but her knowledge, identity and independence belong to Codex Nexus.



## Decision Owner



**Founder:** Antonino Mangano



**AI Development Partner:** Astra



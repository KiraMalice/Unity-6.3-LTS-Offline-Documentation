---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/AnimationStateMachines.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/AnimationStateMachines.html"
source_sha256: ccfe5352e6b5ad41cf88b8c9b66a1ab71f1d86547fd62054c9f391da4595a95a
---

# Animation state machine

It’s common for a character or a GameObject to have several animations for the different actions it performs in a game. For example, a character might breath and sway slightly when idle, walk when commanded, and raise their arms when they fall from a platform. A sliding door might open, close, or jam.

Mecanim uses a state machine to arrange these actions. A state machine is a graph of nodes and connecting lines that resembles a flowchart. A state machine plays the animation linked to the current action and determines the next action. You can create a state machine for each character and GameObject in your scene.

| **Topic** | **Description** |
| --- | --- |
| **[State machine basics](StateMachineBasics.md)** | Learn core state machine concepts and build animation flow in the Animator window. |
| **[Animation states](class-State.md)** | Configure states, motions, and defaults to control what each state plays. |
| **[Animation parameters](AnimationParameters.md)** | Control state logic with scriptable parameters. |
| **[State machine transitions](StateMachineTransitions.md)** | Simplify complex controllers with Entry and Exit transitions between state machines. |
| **[Animation transitions](class-Transition.md)** | Blend between states and define when transitions are triggered. |
| **[Animation blend trees](animation-blend-trees.md)** | Blend similar motions smoothly using parameters and normalized time. |
| **[State machine behaviors](StateMachineBehaviours.md)** | Attach behavior scripts to states to run code on enter, update, and exit. |
| **[Sub-state machines](NestedStateMachines.md)** | Group related states into nested machines to keep large graphs manageable. |
| **[Animation layers](AnimationLayers.md)** | Separate animation with layered controllers, masks, and blending modes. |
| **[State machine solo and mute](AnimationSoloMute.md)** | Preview transitions faster by soloing key paths and muting irrelevant ones. |
| **[Target matching](TargetMatching.md)** | Match character parts to precise world targets during specific animation windows. |

## Additional resources

- [Humanoid Avatar](AvatarCreationandSetup.md)
- [Create an Animator Controller](AnimatorControllerCreation.md)

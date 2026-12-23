---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorUpdateMode.Fixed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorUpdateMode.Fixed.html"
source_sha256: 2f61da10dfd970e25857d0e860a788c52bce98df702d1e13d5db5a3012b764f8
---

# [AnimatorUpdateMode](AnimatorUpdateMode.md).Fixed

## Declaration

```csharp

```

### Description

Animator updates in the FixedUpdate loop. This is ideal for physics-driven animations that require frame rate independence.

This mode ensures that animation updates align with the physics engine's update loop, maintaining smooth and consistent physics interactions regardless of the frame rate. By default, it synchronizes with the FixedUpdate loop, but this can be reconfigured for specific project requirements. Essential for animations tightly coupled with physics simulations, such as character rigs and vehicle dynamics. Ensure [Animator.animatePhysics](Animator-animatePhysics.md) is set to true for accurate synchronization with physics calculations and collision responses.

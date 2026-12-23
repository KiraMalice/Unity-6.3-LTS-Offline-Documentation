---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-runtimeAnimatorController.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-runtimeAnimatorController.html"
source_sha256: dfd902bac5e9b29d95caa40cdaf670d52efbb926a801174cee3d4506bf5cccbf
---

# [Animator](Animator.md).runtimeAnimatorController

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public RuntimeAnimatorController runtimeAnimatorController;
```

### Description

The runtime representation of AnimatorController that controls the Animator.

Swapping [Animator.runtimeAnimatorController](Animator-runtimeAnimatorController.md) with an [AnimatorOverrideController](AnimatorOverrideController.md) based on the same [AnimatorController](Animations.AnimatorController.md) at runtime doesn't reset state machine's current state.

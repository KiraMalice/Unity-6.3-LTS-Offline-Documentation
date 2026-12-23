---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-targetPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-targetPosition.html"
source_sha256: 2f088cd46c5b1907048de097ea421c8a5f2b6a9eec7cbe4f77619832084d788e
---

# [Animator](Animator.md).targetPosition

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public Vector3 targetPosition;
```

### Description

Returns the position of the target specified by [SetTarget](Animator.SetTarget.md).

The position is only valid when a frame is being evaluated after the [SetTarget](Animator.SetTarget.md) call. [Animator.applyRootMotion](Animator-applyRootMotion.md) must be enabled for targetPosition to be calculated.

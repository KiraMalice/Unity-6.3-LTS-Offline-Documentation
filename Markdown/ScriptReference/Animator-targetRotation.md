---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-targetRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-targetRotation.html"
source_sha256: 656df38b1936ee053a9c7520709b0ed97059d8c728f2280769b4b2457ba0ff34
---

# [Animator](Animator.md).targetRotation

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public Quaternion targetRotation;
```

### Description

Returns the rotation of the target specified by [SetTarget](Animator.SetTarget.md).

The rotation is only valid when a frame is being evaluated after the [SetTarget](Animator.SetTarget.md) call. [Animator.applyRootMotion](Animator-applyRootMotion.md) must be enabled for targetRotation to be calculated.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-parameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-parameters.html"
source_sha256: fbcfd3b14088da3f6774008117274855f8163c54be025d8473264e459cc4877f
---

# [Animator](Animator.md).parameters

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public AnimatorControllerParameter[] parameters;
```

### Description

The [AnimatorControllerParameter](AnimatorControllerParameter.md) list used by the animator. (Read Only)

In Play mode, the list comes from the first playable controller. Otherwise, the list comes from the AnimatorController associated with this animator.

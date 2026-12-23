---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip.EnsureQuaternionContinuity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip.EnsureQuaternionContinuity.html"
source_sha256: 1c646ccde73492e5317650c32c39d6bbb20acd016dadc5ec97cbeeaa21ac07d4
---

# [AnimationClip](AnimationClip.md).EnsureQuaternionContinuity

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp
public void EnsureQuaternionContinuity();
```

### Description

Realigns quaternion keys to ensure shortest interpolation paths.

This function is called in order to ensure better interpolation of quaternions.
It should be called after animation curves are set.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-bodyPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-bodyPosition.html"
source_sha256: 66fc3a8f499cd45fc27ab323a287c370c21f4d33d063dea4935d38a4924a0428
---

# [Animator](Animator.md).bodyPosition

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public Vector3 bodyPosition;
```

### Description

The position of the body center of mass.

The position is in worldspace. You should only set this value from within an [OnAnimatorIK()](MonoBehaviour.OnAnimatorIK.md) function call.

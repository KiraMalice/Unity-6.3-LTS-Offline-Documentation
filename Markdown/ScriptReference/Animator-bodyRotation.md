---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-bodyRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-bodyRotation.html"
source_sha256: b4f307f8d234bc2f26abcea8bcac7ef3890a688abe94f4c81fbd19c483deaf3d
---

# [Animator](Animator.md).bodyRotation

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public Quaternion bodyRotation;
```

### Description

The rotation of the body center of mass.

The rotation is in worldspace. You should only set this value from within an [OnAnimatorIK()](MonoBehaviour.OnAnimatorIK.md) function call.

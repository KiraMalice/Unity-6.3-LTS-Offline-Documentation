---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-applyRootMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-applyRootMotion.html"
source_sha256: 73bf4afbbc0047c6c43b0301a57321266c0871a450090b2866808517588ad743
---

# [Animator](Animator.md).applyRootMotion

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public bool applyRootMotion;
```

### Description

Should root motion be applied?

Root motion is the effect where an object's entire mesh moves away from its starting point but that motion is created by the animation itself rather than by changing the Transform position. Note that `applyRootMotion` has no effect when the script implements a [MonoBehaviour.OnAnimatorMove](MonoBehaviour.OnAnimatorMove.md) function.  
  
Changing the value of applyRootMotion at runtime will re-initialize the animator.

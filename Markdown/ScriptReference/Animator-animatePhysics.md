---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-animatePhysics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-animatePhysics.html"
source_sha256: 684da4783da072da0b85fb1194f902e4a1ce80b202ae052f15da94691f9510a6
---

# [Animator](Animator.md).animatePhysics

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public bool animatePhysics;
```

### Description

When enabled, the physics system uses animated transforms from GameObjects with kinematic Rigidbody components to influence other GameObjects.

For example, enable animatePhysics to apply velocity and friction from an animated platform to GameObjects on the platform. For velocity and friction to be applied, the platform GameObject must have a kinematic Rigidbody. To make a Rigidbody kinematic, enable the Is Kinematic property in the Rigidbody component.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation-animatePhysics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation-animatePhysics.html"
source_sha256: e3d39b5847629b5eee1d9ab6fa47fa3667263d02e382303111504caa76d46726
---

# [Animation](Animation.md).animatePhysics

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public bool animatePhysics;
```

### Description

When enabled, the physics system uses animated transforms from GameObjects with kinematic Rigidbody components to influence other GameObjects.

For example, enable animatePhysics to apply velocity and friction from an animated platform to GameObjects on the platform.
For velocity and friction to be applied, the platform GameObject must have a kinematic Rigidbody. To make a Rigidbody kinematic, enable the Is Kinematic property in the Rigidbody component.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain-friction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain-friction.html"
source_sha256: 7fa7bb249f1a7d8b5c14260feb7b25348c4ebd03f65dc95d371dd755eee21b76
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).friction

## Declaration

```csharp
public float friction;
```

### Description

The friction of the owned chain shapes.
Usually this is within the range [0, 1]. Values higher than 1 will result in energy being added which can lead to an unstable simulation.

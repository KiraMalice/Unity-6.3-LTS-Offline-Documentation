---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial-staticFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial-staticFriction.html"
source_sha256: 556be131f58b09d62c902f6c82fbd2323697b8a5efedf497bcff77fbebf245f6
---

# [PhysicsMaterial](PhysicsMaterial.md).staticFriction

[Switch to Manual](../Manual/class-PhysicsMaterial.md "Go to PhysicsMaterial Component in the Manual")

## Declaration

```csharp
public float staticFriction;
```

### Description

The friction coefficient used when an object is lying on a surface.

Must be greater than or equal to zero. Natural materials will usually have a friction coefficient between 0 (no friction at all, like slippery ice) and 1 (full friction, like rubber). Values larger than 1 are possible, and may be realistic for sticky materials.

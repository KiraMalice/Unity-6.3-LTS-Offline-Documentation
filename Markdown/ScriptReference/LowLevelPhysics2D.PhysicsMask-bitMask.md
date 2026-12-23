---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMask-bitMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMask-bitMask.html"
source_sha256: 18374eec620e72b8212970995aa8ad71df4bbd4248b342c5a4ecfdc6cd3cf2d0
---

# [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md).bitMask

## Declaration

```csharp
public ulong bitMask;
```

### Description

A 64-bit mask, effectively 64 flags.

This is exposed directly as a field rather than a property as it is extremely unlikely to ever change and causes usability issues as a property.

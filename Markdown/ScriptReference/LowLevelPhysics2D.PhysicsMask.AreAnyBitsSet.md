---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMask.AreAnyBitsSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMask.AreAnyBitsSet.html"
source_sha256: 32eaf4eb24466715c20e21cb41c5ee4aaae839f303d6524a45c72783cb8d5669
---

# [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md).AreAnyBitsSet

## Declaration

```csharp
public bool AreAnyBitsSet(LowLevelPhysics2D.PhysicsMask physicsMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsMask | The PhysicsMask bits to compare to this PhysicsMask. If this is zero, false will always be returned. |

### Returns

**bool**
True if any set bits in the specified PhysicsMask are also set in this PhysicsMask, false otherwise.

### Description

Checks if any of the provided PhysicsMask set bits are also set in this PhysicsMask.

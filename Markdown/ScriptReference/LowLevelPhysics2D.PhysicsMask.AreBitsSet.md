---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMask.AreBitsSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMask.AreBitsSet.html"
source_sha256: 8307a2467face0feac3b386f1a41cd31585dbf81b33d1fa46f041d97b19ba6d1
---

# [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md).AreBitsSet

## Declaration

```csharp
public bool AreBitsSet(LowLevelPhysics2D.PhysicsMask physicsMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsMask | The PhysicsMask bits to compare to this PhysicsMask. If this is zero, false will always be returned. |

### Returns

**bool**
True if all bits in the specified PhysicsMask are also set in this PhysicsMask, false otherwise.

### Description

Checks if all the provided PhysicsMask set bits are also set in this PhysicsMask.

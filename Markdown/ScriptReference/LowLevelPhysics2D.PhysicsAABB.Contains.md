---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsAABB.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsAABB.Contains.html"
source_sha256: cb74bedcd2ebbb3d47b7585d11ad6472204999115ce794a2a8c23a4bfd401e56
---

# [PhysicsAABB](LowLevelPhysics2D.PhysicsAABB.md).Contains

## Declaration

```csharp
public bool Contains(LowLevelPhysics2D.PhysicsAABB aabb);
```

### Parameters

| Parameter | Description |
| --- | --- |
| aabb | The AABB to check being contained by this AABB. |

### Returns

**bool**
True if the specified AABB is contained by this AABB. False if not.

### Description

Checks if the AABB contains (completely encapsulates) the specified AABB.

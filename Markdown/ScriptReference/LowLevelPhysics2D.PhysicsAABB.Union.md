---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsAABB.Union.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsAABB.Union.html"
source_sha256: 9429364171d5d34672857efad87e97220b485d1b1778b530bf761256bf939e99
---

# [PhysicsAABB](LowLevelPhysics2D.PhysicsAABB.md).Union

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsAABB Union(LowLevelPhysics2D.PhysicsAABB aabb);
```

### Parameters

| Parameter | Description |
| --- | --- |
| aabb | The AABB to create a union with. |

### Returns

**PhysicsAABB**
The results of the union.

### Description

Create a union of the specified AABB and this AABB where resulting AABB completely encapsulates both AABB.

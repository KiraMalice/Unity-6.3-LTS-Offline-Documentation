---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsAABB.Overlap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsAABB.Overlap.html"
source_sha256: 7f6e64832f3e4387f3a697aa2dd452d4089ac41c87cb101b492e9815e91e92f3
---

# [PhysicsAABB](LowLevelPhysics2D.PhysicsAABB.md).Overlap

## Declaration

```csharp
public bool Overlap(LowLevelPhysics2D.PhysicsAABB aabb);
```

### Parameters

| Parameter | Description |
| --- | --- |
| aabb | The AABB to check overlap with. |

### Returns

**bool**
True if overlapped, false if not.

### Description

Check if the specified AABB overlaps this AABB.

---

## Declaration

```csharp
public bool Overlap(Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The point to check overlap with. |

### Returns

**bool**
True if overlapped, false if not.

### Description

Check if the specified point overlaps this AABB.

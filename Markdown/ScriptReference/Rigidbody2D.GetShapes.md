---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.GetShapes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.GetShapes.html"
source_sha256: 7659eb81de6bb2e51634eddb0b9f9e758e17a1e1f1eb0783a18a46d86bb2f6cc
---

# [Rigidbody2D](Rigidbody2D.md).GetShapes

## Declaration

```csharp
public int GetShapes(PhysicsShapeGroup2D physicsShapeGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsShapeGroup | The [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md) to store the retrieved [PhysicsShape2D](PhysicsShape2D.md) in. |

### Returns

**int**
Returns the number of [PhysicsShape2D](PhysicsShape2D.md) retrieved from the [Rigidbody2D](Rigidbody2D.md).

### Description

Gets all the [PhysicsShape2D](PhysicsShape2D.md) used by all [Collider2D](Collider2D.md) attached to the [Rigidbody2D](Rigidbody2D.md).

Where [Collider2D.GetShapes](Collider2D.GetShapes.md) will retrieve all shapes used by a specific [Collider2D](Collider2D.md), this method will return all the shapes on all [Collider2D](Collider2D.md) attached to the [Rigidbody2D](Rigidbody2D.md).  
  
For a complete description of how retrieving shapes works, refer to [Collider2D.GetShapes](Collider2D.GetShapes.md).

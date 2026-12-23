---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsShapeGroup2D-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsShapeGroup2D-ctor.html"
source_sha256: e53240430305940336936fdfe7e1cb6f5cad451a77bb3898ec50d84519b7472f
---

# PhysicsShapeGroup2D Constructor

## Declaration

```csharp
public PhysicsShapeGroup2D(int shapeCapacity = 1,
int vertexCapacity = 8);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeCapacity | The initial capacity of the [PhysicsShape2D](PhysicsShape2D.md) list used to contain the shapes. |
| vertexCapacity | The initial capacity of the [vertices](Vector2.md) list used to contain the shape geometry. |

### Description

Initializes and returns an instance of [PhysicsShapeGroup2D](PhysicsShapeGroup2D.md). The shape group will be empty and ready for use by [Collider2D.GetShapes](Collider2D.GetShapes.md), [Rigidbody2D.GetShapes](Rigidbody2D.GetShapes.md) or manually adding shapes.

Both the `shapeCapacity` and `vertexCapacity` should be set high enough so that new allocations are not required and therefore no garbage collection work is produced.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.GetPhysicsShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.GetPhysicsShape.html"
source_sha256: e31eafc32e78e39185c8955081734aff4af6a020e38a48b9e17e6b033a6f5f27
---

# [Sprite](Sprite.md).GetPhysicsShape

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public ReadOnlySpan<Vector2> GetPhysicsShape(int shapeIdx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIdx | The index of the physics shape to retrieve. |

### Returns

**ReadOnlySpan<Vector2>**
The physics shape as a span of vertices. It is recommended that you immediately extract what information you need and not directly reference the returned data as any subsequent change to the physics shape(s) could result in a crash when iterating the span.

### Description

Gets a physics shape from the Sprite by its index.

A *physics shape* is a cyclic sequence of line segments between points that define the outline of the Sprite used for physics. Since the Sprite can have holes and discontinuous parts, its outline is not necessarily defined by a single physics shape.

---

## Declaration

```csharp
public int GetPhysicsShape(int shapeIdx,
List<Vector2> physicsShape);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIdx | The index of the physics shape to retrieve. |
| physicsShape | An ordered list of the points in the selected physics shape to store points in. |

### Returns

**int**
The number of points stored in the given list.

### Description

Gets a physics shape from the Sprite by its index.

A *physics shape* is a cyclic sequence of line segments between points that define the outline of the Sprite used for physics. Since the Sprite can have holes and discontinuous parts, its outline is not necessarily defined by a single physics shape.

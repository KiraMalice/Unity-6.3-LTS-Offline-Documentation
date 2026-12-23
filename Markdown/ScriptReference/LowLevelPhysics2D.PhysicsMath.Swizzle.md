---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsMath.Swizzle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsMath.Swizzle.html"
source_sha256: dd12cb1cab98089c3c277c96e0969a3c7b13b5d20774ad4df205a0ee774157fc
---

# [PhysicsMath](LowLevelPhysics2D.PhysicsMath.md).Swizzle

## Declaration

```csharp
public static Vector3 Swizzle(Vector3 position,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The 3D position to transform. |
| transformPlane | The transform plane to use. |

### Returns

**Vector3**
The transformed position.

### Description

Transform a 3D position into a 3D position using the selected transform plane.

---

## Declaration

```csharp
public static Vector4 Swizzle(Vector4 position,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The 3D position to transform. |
| transformPlane | The transform plane to use. |

### Returns

**Vector4**
The transformed position.

### Description

Transform a 3D position (with perspective divide) into a 3D position using the selected transform plane.

---

## Declaration

```csharp
public static Matrix4x4 Swizzle(Matrix4x4 matrix,
LowLevelPhysics2D.PhysicsWorld.TransformPlane transformPlane);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The Matrix position to transform. |
| transformPlane | The transform plane to use. |

### Returns

**Matrix4x4**
The transformed matrix.

### Description

Transform a Matrix position (with perspective divide) into a Matrix position using the selected transform plane.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.TransformBezierPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.TransformBezierPath.html"
source_sha256: 44394d84712da9fe099a87844a9903fd62e03f5b2c280a49e9f493229b5fdd97
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).TransformBezierPath

## Declaration

```csharp
public static BezierPathSegment[] TransformBezierPath(BezierPathSegment[] path,
Vector2 translation,
float rotation,
Vector2 scaling);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path to transform |
| translation | The translation to apply |
| rotation | The rotation to apply, in radians |
| scaling | The scaling to apply |

### Returns

**BezierPathSegment[]**
The transformed path

### Description

Transforms a path by a transformation matrix.

---

## Declaration

```csharp
public static BezierPathSegment[] TransformBezierPath(BezierPathSegment[] path,
Unity.VectorGraphics.Matrix2D matrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path to transform |
| matrix | The transformation matrix to apply on the curve segment |

### Returns

**BezierPathSegment[]**
The transformed path

### Description

Transforms a path by a transformation matrix.

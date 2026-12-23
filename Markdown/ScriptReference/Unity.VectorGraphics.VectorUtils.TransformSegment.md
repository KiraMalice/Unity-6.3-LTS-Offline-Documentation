---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.TransformSegment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.TransformSegment.html"
source_sha256: 83d725f6c68019a9e9a580343a5cfa2faef626c2665b1d053bc6cb9a88d8ab7e
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).TransformSegment

## Declaration

```csharp
public static Unity.VectorGraphics.BezierSegment TransformSegment(Unity.VectorGraphics.BezierSegment segment,
Vector2 translation,
float rotation,
Vector2 scaling);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment to transform |
| translation | The translation to apply on the curve segment |
| rotation | The rotation to apply on the curve segment |
| scaling | The scaling to apply on the curve segment |

### Returns

**BezierSegment**
The transformed curve segment

### Description

Transforms a curve segment by a translation, rotation and scaling.

---

## Declaration

```csharp
public static Unity.VectorGraphics.BezierSegment TransformSegment(Unity.VectorGraphics.BezierSegment segment,
Unity.VectorGraphics.Matrix2D matrix);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segment | The curve segment to transform |
| matrix | The transformation matrix to apply on the curve segment |

### Returns

**BezierSegment**
The transformed curve segment

### Description

Transforms a curve segment by a transformation matrix.

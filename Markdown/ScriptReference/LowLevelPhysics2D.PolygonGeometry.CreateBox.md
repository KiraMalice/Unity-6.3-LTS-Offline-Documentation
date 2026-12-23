---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.CreateBox.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.CreateBox.html"
source_sha256: 1d1f89a62bb9f39f78fd375bab48ff11fb5bd2b7eb3be2167e62d5a1752aa990
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).CreateBox

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry CreateBox(Vector2 size,
float radius,
bool inscribe);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | The full size of the box. |
| radius | The radius to use. |
| inscribe | When true, the specified size will be inclusive of the specified radius. If true, a warning will be produced if the radius is greater-than or equal-to twice the specified size. |

### Returns

**PolygonGeometry**
The created geometry.

### Description

Create a Polygon as a four-sided box.

---

## Declaration

```csharp
public static LowLevelPhysics2D.PolygonGeometry CreateBox(Vector2 size,
float radius,
LowLevelPhysics2D.PhysicsTransform transform,
bool inscribe);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | The full size of the box. |
| radius | The radius to use. |
| transform | The transform used to specify where the geometry is positioned. |
| inscribe | When true, the specified size will be inclusive of the specified radius. If true, a warning will be produced if the radius is greater-than or equal-to twice the specified size. |

### Returns

**PolygonGeometry**
The created geometry.

### Description

Create a Polygon as a four-sided box.

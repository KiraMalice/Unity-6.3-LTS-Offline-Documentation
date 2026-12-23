---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.DrawGeometry.html"
source_sha256: 32db869a20ac19cc8fc9cd07eff1c7431a9d93ae2e24a7b422cea152dc947cae
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).DrawGeometry

## Declaration

```csharp
public void DrawGeometry(LowLevelPhysics2D.CircleGeometry geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. Here, the color alpha is used only for the interior fill color but will never be completely opaque. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw the specified Circle Geometry.
This is only used in the Unity Editor or in a Development Player.
See [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md).

---

## Declaration

```csharp
public void DrawGeometry(ReadOnlySpan<CircleGeometry> geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. Here, the color alpha is used only for the interior fill color but will never be completely opaque. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw the specified span of Circle Geometry.
This is only used in the Unity Editor or in a Development Player.
See [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md).

---

## Declaration

```csharp
public void DrawGeometry(LowLevelPhysics2D.CapsuleGeometry geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. Here, the color alpha is used only for the interior fill color but will never be completely opaque. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw the specified Capsule geometry.
This is only used in the Unity Editor or in a Development Player.
See [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md).

---

## Declaration

```csharp
public void DrawGeometry(ReadOnlySpan<CapsuleGeometry> geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. Here, the color alpha is used only for the interior fill color but will never be completely opaque. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw the specified span of Capsule geometry.
This is only used in the Unity Editor or in a Development Player.
See [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md).

---

## Declaration

```csharp
public void DrawGeometry(LowLevelPhysics2D.PolygonGeometry geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. Here, the color alpha is used only for the interior fill color but will never be completely opaque. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw the specified Polygon geometry.
This is only used in the Unity Editor or in a Development Player.
See [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).

---

## Declaration

```csharp
public void DrawGeometry(ReadOnlySpan<PolygonGeometry> geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime,
LowLevelPhysics2D.PhysicsWorld.DrawFillOptions drawFillOptions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. Here, the color alpha is used only for the interior fill color but will never be completely opaque. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |
| drawFillOptions | Controls what aspects of the primitive is drawn. |

### Description

Draw the specified span of Polygon geometry.
This is only used in the Unity Editor or in a Development Player.
See [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).

---

## Declaration

```csharp
public void DrawGeometry(LowLevelPhysics2D.SegmentGeometry geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |

### Description

Draw the specified Segment geometry.
This is only used in the Unity Editor or in a Development Player.
See [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md).

---

## Declaration

```csharp
public void DrawGeometry(ReadOnlySpan<SegmentGeometry> geometry,
LowLevelPhysics2D.PhysicsTransform transform,
Color color,
float lifetime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to draw. |
| transform | The transform to use on the specified geometry. |
| color | The color to draw with. |
| lifetime | How long the element should be drawn for, in seconds. The default is zero indicating that it should only be drawn once. Lifetime is only used when the world is playing. |

### Description

Draw the specified span Segment geometry.
This is only used in the Unity Editor or in a Development Player.
See [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md).

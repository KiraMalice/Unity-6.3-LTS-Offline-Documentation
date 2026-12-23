---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapeInput-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapeInput-ctor.html"
source_sha256: a19681d22d7c5aa0f35cd4b179c4248976d5b02ae9ffed1b67f5494b6f09b01e
---

# PhysicsQuery.CastShapeInput Constructor

## Declaration

```csharp
public PhysicsQuery.CastShapeInput();
```

### Description

Create a default cast shape input.

---

## Declaration

```csharp
public PhysicsQuery.CastShapeInput(LowLevelPhysics2D.CircleGeometry circleGeometry,
Vector2 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| circleGeometry | The geometry to use. |
| translation | The cast translation to use. |

### Description

Create a CastShapeInput the specified [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md).
You may want to also translate the geometry into the space you require.

---

## Declaration

```csharp
public PhysicsQuery.CastShapeInput(LowLevelPhysics2D.CapsuleGeometry capsuleGeometry,
Vector2 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| capsuleGeometry | The geometry to use. |
| translation | The cast translation to use. |

### Description

Create a CastShapeInput the specified [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md).
You may want to also translate the geometry into the space you require.

---

## Declaration

```csharp
public PhysicsQuery.CastShapeInput(LowLevelPhysics2D.SegmentGeometry segmentGeometry,
Vector2 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segmentGeometry | The geometry to use. |
| translation | The cast translation to use. |

### Description

Create a CastShapeInput the specified [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md).
You may want to also translate the geometry into the space you require.

---

## Declaration

```csharp
public PhysicsQuery.CastShapeInput(LowLevelPhysics2D.PolygonGeometry polygonGeometry,
Vector2 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| polygonGeometry | The geometry to use. |
| translation | The cast translation to use. |

### Description

Create a CastShapeInput the specified [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).
You may want to also translate the geometry into the space you require.

---

## Declaration

```csharp
public PhysicsQuery.CastShapeInput(LowLevelPhysics2D.ChainSegmentGeometry chainSegmentGeometry,
Vector2 translation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| chainSegmentGeometry | The geometry to use. |
| translation | The cast translation to use. |

### Description

Create a CastShapeInput the specified [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md).
You may want to also translate the geometry into the space you require.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry-ctor.html"
source_sha256: 42b2cdbaf170437913660351a3e0a296328b4a57ff600d69f01fe0bea4231ea1
---

# ChainSegmentGeometry Constructor

## Declaration

```csharp
public ChainSegmentGeometry();
```

### Description

Create a default ChainSegment.
See [ChainSegmentGeometry.defaultGeometry](LowLevelPhysics2D.ChainSegmentGeometry-defaultGeometry.md).

---

## Declaration

```csharp
public ChainSegmentGeometry(LowLevelPhysics2D.SegmentGeometry segmentGeometry,
Vector2 ghost1,
Vector2 ghost2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| segmentGeometry | The segment geometry. |
| ghost1 | The 'ghost' vertex preceding [SegmentGeometry.point1](LowLevelPhysics2D.SegmentGeometry-point1.md). |
| ghost2 | The 'ghost' vertex following [SegmentGeometry.point2](LowLevelPhysics2D.SegmentGeometry-point2.md). |

### Description

Create a default ChainSegment.

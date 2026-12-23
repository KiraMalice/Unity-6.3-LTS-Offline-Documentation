---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Painter2D.Arc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Painter2D.Arc.html"
source_sha256: e74c0d0a1217bd6687da9288ff4b2dc99b8313d5653854ff40e41c8ebb596178
---

# [Painter2D](UIElements.Painter2D.md).Arc

## Declaration

```csharp
public void Arc(Vector2 center,
float radius,
UIElements.Angle startAngle,
UIElements.Angle endAngle,
UIElements.ArcDirection direction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center position of the arc. |
| radius | The radius of the arc. |
| startAngle | The starting angle the arc. |
| endAngle | The ending angle of the arc. |
| direction | The direction of the arc (default=clock-wise). |

### Description

Adds an arc to the current sub-path to the provided position, radius and angles.

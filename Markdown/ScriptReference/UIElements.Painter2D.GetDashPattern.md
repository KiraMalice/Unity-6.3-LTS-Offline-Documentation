---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Painter2D.GetDashPattern.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Painter2D.GetDashPattern.html"
source_sha256: ad06376c805335d557a98df07a4c6861daa0c42ebc461693f9dfe516e2b9dc96
---

# [Painter2D](UIElements.Painter2D.md).GetDashPattern

## Declaration

```csharp
public int GetDashPattern(Span<float> values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| values | The destination span. Must have a length greater than or equal to the current dash pattern length. Pass an empty span to query the required length without copying. |

### Returns

**int**
The number of elements in the dash pattern. If is too short to hold the
pattern, returns 0 and no data is copied.

### Description

Copies the current dash pattern into the provided span.

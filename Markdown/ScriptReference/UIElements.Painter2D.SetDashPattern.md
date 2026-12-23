---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Painter2D.SetDashPattern.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Painter2D.SetDashPattern.html"
source_sha256: 4dc21b404ce1a0def03b3b2d42dbbf649f04b1acf81e2e6c0025a3ac8e6e3cf8
---

# [Painter2D](UIElements.Painter2D.md).SetDashPattern

## Declaration

```csharp
public void SetDashPattern(ReadOnlySpan<float> pattern);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pattern | The dash pattern values to set. |

### Description

Sets the dash pattern to use when drawing paths using [Stroke](Unity.VectorGraphics.Stroke.md).
Use GetDashPattern to retrieve the current pattern.

---

## Declaration

```csharp
public void SetDashPattern(float dash,
float gap);
```

### Description

Sets a simple dash-gap pattern to use when drawing paths using [Stroke](Unity.VectorGraphics.Stroke.md).

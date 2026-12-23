---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Painter2D-strokeGradient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Painter2D-strokeGradient.html"
source_sha256: f1de03643855fc9ac720b345851b3eab662e12808dd83d638e77f41dde7181c2
---

# [Painter2D](UIElements.Painter2D.md).strokeGradient

## Declaration

```csharp
public Gradient strokeGradient;
```

### Description

The stroke gradient to use when using [Stroke](Unity.VectorGraphics.Stroke.md).

Setting a stroke gradient will override the currently set strokeColor.
Setting a null stroke gradient will remove it and fall back on the currently set strokeColor.

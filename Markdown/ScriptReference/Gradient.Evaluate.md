---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gradient.Evaluate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gradient.Evaluate.html"
source_sha256: cf9c3ac3b411b02a3b9e1b6bf9d49bb9252994053fa55f450c223b0fe7afd795
---

# [Gradient](Gradient.md).Evaluate

## Declaration

```csharp
public Color Evaluate(float time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | Time of the evaluation (0 - 1). |

### Description

Calculate color at a given time.

Gradient color and alpha keys are blended and interpolated depending on the gradient [mode](Gradient-mode.md).  
  
Unity clamps the colors and alpha if you use a value for `time` that's smaller than `0` or larger than `1`.   
  
Additional resources: [mode](Gradient-mode.md), [GradientMode](GradientMode.md), [SetKeys](Gradient.SetKeys.md).

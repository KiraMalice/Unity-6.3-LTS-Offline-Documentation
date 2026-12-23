---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gradient-mode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gradient-mode.html"
source_sha256: f438b2b987085461c44d4768c3fe0bde65bd0296f96d65ca6c55f772bbb7b8a0
---

# [Gradient](Gradient.md).mode

## Declaration

```csharp
public GradientMode mode;
```

### Description

Controls how the gradient colors are interpolated.

The default interpolation mode is [GradientMode.Blend](GradientMode.Blend.md). Note that [GradientMode.PerceptualBlend](GradientMode.PerceptualBlend.md) can often
result in a more natural looking color blend, especially between very different colors. It is slightly more expensive to
calculate than the default Blend mode.  
  
Additional resources: [GradientMode](GradientMode.md), [Gradient.Evaluate](Gradient.Evaluate.md).

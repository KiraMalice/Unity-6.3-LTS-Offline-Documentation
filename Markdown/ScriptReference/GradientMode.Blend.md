---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GradientMode.Blend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GradientMode.Blend.html"
source_sha256: 78618c8115e70e614d260ca0a5fc9cbe5167278f21c428b7e3db03fd9ddf5712
---

# [GradientMode](GradientMode.md).Blend

## Declaration

```csharp

```

### Description

Linearly interpolate between the gradient keys.

This mode finds the two keys adjacent to the requested evaluation time, and interpolates between them.  
  
Note that a simple linear interpolation between color keys of very different hue can look unnatural. Using
[GradientMode.PerceptualBlend](GradientMode.PerceptualBlend.md) can often result in a more natural looking color blend.  
  
Additional resources: [Gradient.mode](Gradient-mode.md), [Gradient.Evaluate](Gradient.Evaluate.md).

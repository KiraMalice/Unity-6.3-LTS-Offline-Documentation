---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GradientMode.PerceptualBlend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GradientMode.PerceptualBlend.html"
source_sha256: b76a8329f82d4dafe4dfbdc9dfd090f74306caf22b26b10bfb3d3b50da7bdf86
---

# [GradientMode](GradientMode.md).PerceptualBlend

## Declaration

```csharp

```

### Description

Linearly interpolate between the gradient keys, using a perceptual color space for colors.

This mode finds the two keys adjacent to the requested evaluation time, and interpolates between them.  
  
Color keys are interpolated using a perceptual "[Oklab](https://bottosson.github.io/posts/oklab/)" color space, which often
produces more visually pleasing results than a simple [GradientMode.Blend](GradientMode.Blend.md) interpolation. It is slightly more expensive
to calculate than the simple blend mode though.  
  
Additional resources: [Gradient.mode](Gradient-mode.md), [Gradient.Evaluate](Gradient.Evaluate.md), [Gradient.colorSpace](Gradient-colorSpace.md).

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Gradient-colorSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Gradient-colorSpace.html"
source_sha256: 81af623cb5ab63e74bcb573b328945d090e5010ac3a26e474f20a0fa37f8fcb4
---

# [Gradient](Gradient.md).colorSpace

## Declaration

```csharp
public ColorSpace colorSpace;
```

### Description

Indicates the color space that the gradient color keys are using.

Color space setting is automatically set up by the gradient editor, based on [GradientUsageAttribute.colorSpace](GradientUsageAttribute-colorSpace.md) value.  
  
If you are creating gradients from C# code, this value needs to be set manually. Default value assumes that [colorKeys](Gradient-colorKeys.md) are expressed in
[ColorSpace.Gamma](ColorSpace.Gamma.md) sRGB. Set this to [ColorSpace.Linear](ColorSpace.Linear.md) if color keys are expressed as linear values.  
  
Currently only the [GradientMode.PerceptualBlend](GradientMode.PerceptualBlend.md) mode needs to know the color space; the value is ignored for other modes.

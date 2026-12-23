---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MinMaxGradient.Evaluate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MinMaxGradient.Evaluate.html"
source_sha256: 264dc10299bb1fed459b2567c439f91e55e761ed3dd25b183e59c340f5a86208
---

# [ParticleSystem.MinMaxGradient](ParticleSystem.MinMaxGradient.md).Evaluate

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Color Evaluate(float time);
```

## Declaration

```csharp
public Color Evaluate(float time,
float lerpFactor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | Normalized time (in the range 0 - 1, where 1 represents 100%) at which to evaluate the gradient. This is valid when [ParticleSystem.MinMaxGradient.mode](ParticleSystem.MinMaxGradient-mode.md) is set to [ParticleSystemGradientMode.Gradient](ParticleSystemGradientMode.Gradient.md) or [ParticleSystemGradientMode.TwoGradients](ParticleSystemGradientMode.TwoGradients.md). |
| lerpFactor | Blend between the two gradients/colors (Valid when [ParticleSystem.MinMaxGradient.mode](ParticleSystem.MinMaxGradient-mode.md) is set to [ParticleSystemGradientMode.TwoColors](ParticleSystemGradientMode.TwoColors.md) or [ParticleSystemGradientMode.TwoGradients](ParticleSystemGradientMode.TwoGradients.md)). |

### Returns

**Color**
Calculated gradient/color value.

### Description

Manually query the gradient to calculate colors based on what mode it is in.

This automatically clamps the time and lerpFactor properties between 0 and 1.

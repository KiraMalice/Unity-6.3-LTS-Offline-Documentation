---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-shadowNormalBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-shadowNormalBias.html"
source_sha256: 0cd899c7d10db91a769a57305f0f75f839288bbc7be8650f1f1f3912633f85ad
---

# [Light](Light.md).shadowNormalBias

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float shadowNormalBias;
```

### Description

Shadow mapping normal-based bias.

Shadow caster surfaces are pushed inwards along their normals by this amount, to help prevent self-shadowing ("shadow acne") artifacts. Units of normal-based bias are expressed in terms of shadowmap texel size; typically values between 0.3-0.7 work well.  
  
Larger values prevent shadow acne better, at expense of making shadow shape smaller than the object actually is.  
  
Currently normal-based bias is only implemented for directional lights; it has no effect for other light types.  
  
Additional resources: [shadows](Light-shadows.md), [shadowBias](Light-shadowBias.md) properties.

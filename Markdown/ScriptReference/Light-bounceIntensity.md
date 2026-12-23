---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-bounceIntensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-bounceIntensity.html"
source_sha256: f028a135bbcfc510df61f4ce131fe795177a3fdf3e411c39ee0b77898eb4e80f
---

# [Light](Light.md).bounceIntensity

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public float bounceIntensity;
```

### Description

The multiplier that defines the strength of the bounce lighting.

0 means no bounce light (only direct lighting) will be produced.
1 is physically correct behaviour and the default. The intensity of indirect lighting scales the same with the intensity of the light.
A value larger than 1 means an artificially high amount of bounce light will be emitted.

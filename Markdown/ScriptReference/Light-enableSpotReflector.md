---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-enableSpotReflector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-enableSpotReflector.html"
source_sha256: 6e2bc1bfa8ff4a4f83c8c8158723b65ce665e7ac6a1b71c958e7b66b1ed4ed4a
---

# [Light](Light.md).enableSpotReflector

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public bool enableSpotReflector;
```

### Description

Wether a Spot Light should simulate having a reflector.

When enabled, indicates that the Spot Light intensity should be simulated using a reflector. This means the narrower the Outer Angle, the more intense the Spot Light. When disabled, the intensity of the Light should match that of a Point Light and thus remains constant regardless of the Outer Angle. Only relevant for Spot Lights measued in [LightUnit.Lumen](Rendering.LightUnit.Lumen.md). Only Scriptable Render Pipelines use this property; the built-in renderer does not support it.  
  
Additional resources: [LightUnit](Rendering.LightUnit.md), [Light component](../Manual/class-Light.md).

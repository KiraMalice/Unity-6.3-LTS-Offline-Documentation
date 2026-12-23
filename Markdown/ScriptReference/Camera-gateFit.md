---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-gateFit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-gateFit.html"
source_sha256: edc2585779b7f527b0ce25c3189eaba9a395ca1af9ceee0cd28882e39498b82c
---

# [Camera](Camera.md).gateFit

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Camera.GateFitMode gateFit;
```

### Description

There are two gates for a camera, the sensor gate and the resolution gate. The physical camera sensor gate is defined by the [sensorSize](Camera-sensorSize.md) property, the resolution gate is defined by the render target area.

To use this property, enable [usePhysicalProperties](Camera-usePhysicalProperties.md).
Additional resources: [GateFitMode](Camera.GateFitMode.md) enum.

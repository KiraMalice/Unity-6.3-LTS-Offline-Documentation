---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-backgroundColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-backgroundColor.html"
source_sha256: 9c299ae68ba143e668f455ba88cf91702003535e38bf7475cf62347ecb1ecd15
---

# [ReflectionProbe](ReflectionProbe.md).backgroundColor

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public Color backgroundColor;
```

### Description

The color with which the texture of reflection probe will be cleared.

Only used if [clearFlags](ReflectionProbe-clearFlags.md) are set to [CameraClearFlags.SolidColor](CameraClearFlags.SolidColor.md) (or [CameraClearFlags.Skybox](CameraClearFlags.Skybox.md) but the skybox is not set up).
Additional resources: [Camera.clearFlags](Camera-clearFlags.md).

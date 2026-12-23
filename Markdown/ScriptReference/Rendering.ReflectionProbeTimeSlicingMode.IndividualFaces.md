---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ReflectionProbeTimeSlicingMode.IndividualFaces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ReflectionProbeTimeSlicingMode.IndividualFaces.html"
source_sha256: 16e4856672ae74cb84d52a117ffd132d3967a2c91aec8a16e31992d28fe5153c
---

# [ReflectionProbeTimeSlicingMode](Rendering.ReflectionProbeTimeSlicingMode.md).IndividualFaces

## Declaration

```csharp

```

### Description

Spreads the cubemap update over 14 frames, so that each face is rendered per frame. Generates mipmaps over the subsequent 8 frames. This option significantly reduces the impact on the framerate, but may lead to inconsistent results, particularly during dynamic lighting changes.

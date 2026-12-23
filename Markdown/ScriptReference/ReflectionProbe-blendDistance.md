---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe-blendDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe-blendDistance.html"
source_sha256: a1962da61a5af51a5d633586d87eec719622b3b836fea5f4c4f67743612c2b4e
---

# [ReflectionProbe](ReflectionProbe.md).blendDistance

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public float blendDistance;
```

### Description

Distance around probe used for blending (used in deferred probes).

When using deferred shading, reflection probes are rendered per-pixel (instead of one or two probes affecting whole object). Blend distance controls how probes blend with each other; essentially it's the size of the probe blend area. Default blend distance is 1.0.

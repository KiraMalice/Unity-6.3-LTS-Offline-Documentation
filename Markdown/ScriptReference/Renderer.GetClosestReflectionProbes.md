---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer.GetClosestReflectionProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer.GetClosestReflectionProbes.html"
source_sha256: 098243652d3f05c99f969bde471915b957d65d2ca020fd00753539a360428f48
---

# [Renderer](Renderer.md).GetClosestReflectionProbes

## Declaration

```csharp
public void GetClosestReflectionProbes(List<ReflectionProbeBlendInfo> result);
```

### Description

Returns an array of closest reflection probes with weights, weight shows how much influence the probe has on the renderer, this value is also used when blending between reflection probes occur.

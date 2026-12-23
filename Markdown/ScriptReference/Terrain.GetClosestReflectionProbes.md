---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.GetClosestReflectionProbes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.GetClosestReflectionProbes.html"
source_sha256: ad6e731033cd647cd374557b8ee3a0665cf50d44d3511292e53d8174d488ba72
---

# [Terrain](Terrain.md).GetClosestReflectionProbes

## Declaration

```csharp
public void GetClosestReflectionProbes(List<ReflectionProbeBlendInfo> result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| result | [in / out] A list to hold the returned reflection probes and their weights. See [ReflectionProbeBlendInfo](Rendering.ReflectionProbeBlendInfo.md). |

### Description

Fills the list with reflection probes whose AABB intersects with terrain's AABB. Their weights are also provided. Weight shows how much influence the probe has on the terrain, and is used when the blending between multiple reflection probes occurs.

This function won't touch `result` if [Terrain.reflectionProbeUsage](Terrain-reflectionProbeUsage.md) is [ReflectionProbeUsage.Off](Rendering.ReflectionProbeUsage.Off.md), otherwise the original content of the list will be cleared.

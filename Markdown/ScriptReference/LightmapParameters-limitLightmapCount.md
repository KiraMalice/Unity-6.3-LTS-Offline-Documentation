---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters-limitLightmapCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters-limitLightmapCount.html"
source_sha256: afc7ff229a5d55538d408764e720658a9e4f329978f06ae9a14f390bc8f1ad86
---

# [LightmapParameters](LightmapParameters.md).limitLightmapCount

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public bool limitLightmapCount;
```

### Description

If enabled, objects sharing the same lightmap parameters will be packed into [LightmapParameters.maxLightmapCount](LightmapParameters-maxLightmapCount.md) lightmaps.

This setting can be used to limit the number of generated lightmaps. This is achieved by iteratively scaling down the UV layouts until they fit into the specified number of allowed lightmaps.

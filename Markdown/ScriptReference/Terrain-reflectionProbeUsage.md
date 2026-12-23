---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-reflectionProbeUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-reflectionProbeUsage.html"
source_sha256: 569fecbb84d2a9af771cf8dd7a56847c6aff2e4845ee91c8f8b089aa02a1c3e0
---

# [Terrain](Terrain.md).reflectionProbeUsage

## Declaration

```csharp
public Rendering.ReflectionProbeUsage reflectionProbeUsage;
```

### Description

How reflection probes are used for terrain. See [ReflectionProbeUsage](Rendering.ReflectionProbeUsage.md).

If enabled and reflection probes are present in the Scene, a reflection texture will be picked for the terrain object and set as a uniform for the shader.   
Not applicable to materials using built-in Legacy shaders.

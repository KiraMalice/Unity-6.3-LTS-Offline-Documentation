---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightmapParameters.AOAntiAliasingSamples.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightmapParameters.AOAntiAliasingSamples.html"
source_sha256: ba190029db2e0514a395cf19a7a2513ad79beefd47f4e7cfe4122f3e8b5f1a38
---

# [LightmapParameters](LightmapParameters.md).AOAntiAliasingSamples

[Switch to Manual](../Manual/class-LightmapParameters.md "Go to LightmapParameters Component in the Manual")

## Declaration

```csharp
public int AOAntiAliasingSamples;
```

### Description

The maximum number of times to supersample a texel to reduce aliasing in AO.

Increasing this value does not increase baking times as the number of rays is only defined by AO quality. Effectively this parameter controls how to distribute the rays within the texel.

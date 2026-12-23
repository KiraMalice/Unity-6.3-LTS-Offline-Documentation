---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-lightmapBakeType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-lightmapBakeType.html"
source_sha256: 32b3878bffb072a2a3071d869be91bdd076af42ab937b2ce59e305b1c1da39b5
---

# [Light](Light.md).lightmapBakeType

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public LightmapBakeType lightmapBakeType;
```

### Description

This property describes what part of a light's contribution can be baked (Editor only).

If this setting is [LightmapBakeType.Realtime](LightmapBakeType.Realtime.md), realtime indirect GI can be precomputed, and then updated at runtime. If this setting is [LightmapBakeType.Baked](LightmapBakeType.Baked.md), this light will be baked and won't be evaluated at runtime. If this setting is [LightmapBakeType.Mixed](LightmapBakeType.Mixed.md), this light will be a composition of baked and run time evaluation based on the selected Mixed Light mode in the lighting window's Settings tab.  
  
This property is only exposed to Editor scripts. It is not exposed during Play mode.

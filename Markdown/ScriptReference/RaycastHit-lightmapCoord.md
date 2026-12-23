---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RaycastHit-lightmapCoord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RaycastHit-lightmapCoord.html"
source_sha256: 2d0e2ca45e8b5869ed818b0e59fd020f1c929a63d303eebb0570b97d8d19a521
---

# [RaycastHit](RaycastHit.md).lightmapCoord

## Declaration

```csharp
public Vector2 lightmapCoord;
```

### Description

The uv lightmap coordinate at the impact point.

This can be used for sampling the lightmap and setting the sampled color value as the material color of a moving object
to make it roughly match the baked lighting.

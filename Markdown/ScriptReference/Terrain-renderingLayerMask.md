---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-renderingLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-renderingLayerMask.html"
source_sha256: d5bf4b8d275f6c5b1676d013101ed2c79d1a70278a8cafa925f82d63a28d9c0a
---

# [Terrain](Terrain.md).renderingLayerMask

## Declaration

```csharp
public uint renderingLayerMask;
```

### Description

Determines which rendering layers the Terrain renderer lives on.

When using a Scriptable Render Pipeline, you can specify an additional rendering-specific layer mask. This filters the renderers based on the mask the renderer has, and the mask passed to the DrawRenderers command.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TilemapRenderer.Mode.SRPBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TilemapRenderer.Mode.SRPBatch.html"
source_sha256: 1c22c755d19135e5ff035c98caed20918fdd16fb9e4dfa54f031efe64a572d7b
---

# [TilemapRenderer.Mode](Tilemaps.TilemapRenderer.Mode.md).SRPBatch

## Declaration

```csharp

```

### Description

Sends batchable Sprites from the [Tilemap](Tilemaps.Tilemap.md) in chunks to be rendered and can be batched using the Scriptable Render Pipeline (SRP) batching system.

Use this mode if you are using a Scriptable Render Pipeline (SRP) and want Sprites on the Tilemap batch with other related Renderers using the SRP batching system. If you are not using a SRP, this will fallback to the default dynamic batching pipeline.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TilemapCollider2D.ProcessTilemapChanges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TilemapCollider2D.ProcessTilemapChanges.html"
source_sha256: 6c977b083d53f99d4fb7bc7d29b6f26e775c59d4f69778ace2a6145f365163ca
---

# [TilemapCollider2D](Tilemaps.TilemapCollider2D.md).ProcessTilemapChanges

## Declaration

```csharp
public void ProcessTilemapChanges();
```

### Description

Processes Tilemap changes for Collider updates immediately, if there are any.

Tilemap changes for Collider updates are normally handled in the LateUpdate step. If immediate changes are required, use this to have the changes in the Tilemap reflected immediately. Calling this will not process changes if the TilemapCollider2D is not enabled.

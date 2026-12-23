---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DynamicGI.UpdateMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DynamicGI.UpdateMaterials.html"
source_sha256: f7e619250bc0eab3666112b6607a5d209929a8c7a0d08804526fb268dbc77a1a
---

# [DynamicGI](DynamicGI.md).UpdateMaterials

## Declaration

```csharp
Obsolete 


public static void UpdateMaterials(Renderer renderer);
```

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| renderer | The [Renderer](Renderer.md) to use when searching for a system to update. |
| terrain | The [Terrain](Terrain.md) to use when searching for systems to update. |

### Description

Schedules an update of the albedo and emissive textures of a system that contains the renderer or the terrain.

The third overload specifies a region of the terrain that needs to be updated. This makes sure that only the systems that overlap with the specified rectangle get updated, which could help improve performance. The coordinates are specified the same way as in [TerrainData.SetAlphamaps](TerrainData.SetAlphamaps.md).

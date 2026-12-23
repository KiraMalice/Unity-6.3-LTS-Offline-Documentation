---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainExtensions.UpdateGIMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainExtensions.UpdateGIMaterials.html"
source_sha256: a763767e499574edc0112037f3c702df54124ece835e6aad2ddc6e1799dcabf5
---

# [TerrainExtensions](TerrainExtensions.md).UpdateGIMaterials

## Declaration

```csharp
public static void UpdateGIMaterials(Terrain terrain);
```

## Declaration

```csharp
public static void UpdateGIMaterials(Terrain terrain,
int x,
int y,
int width,
int height);
```

### Description

Schedules an update of the albedo and emissive Textures of a system that contains the Terrain.

The second overload specifies a region of the Terrain that needs to be updated. This makes sure that only the systems that overlap with the specified rectangle get updated, which could help improve performance. The coordinates are specified the same way as in [TerrainData.SetAlphamaps](TerrainData.SetAlphamaps.md).

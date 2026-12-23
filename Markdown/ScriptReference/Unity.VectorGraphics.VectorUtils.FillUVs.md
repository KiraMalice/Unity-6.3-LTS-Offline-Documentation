---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.FillUVs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.FillUVs.html"
source_sha256: 172122b011d02fcb77fa946fd3fb9a50e15f9bc8a43e5f9f3be1398482a32e7e
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).FillUVs

## Declaration

```csharp
public static void FillUVs(IEnumerable<Geometry> geoms,
Unity.VectorGraphics.VectorUtils.TextureAtlas texAtlas);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geoms | The geometry that will have its UVs filled |
| texAtlas | The texture atlas used for the UV generation |

### Description

Fill the UVs of the geometry using the provided texture atlas.

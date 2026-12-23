---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.SetupTerrainToolMaterialProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.SetupTerrainToolMaterialProperties.html"
source_sha256: 4318d07d068b33693bb4fc054962e8a7410648cff2a8cd54e3892754ccf1818b
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).SetupTerrainToolMaterialProperties

## Declaration

```csharp
public static void SetupTerrainToolMaterialProperties(TerrainTools.PaintContext paintContext,
ref TerrainTools.BrushTransform brushXform,
Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| paintContext | PaintContext describing the area we are editing, and the terrain space. |
| brushXform | BrushTransform from terrain space to Brush UVs. |
| material | Material to populate with transform properties. |

### Description

Sets up all of the material properties used by functions in TerrainTool.cginc.

TerrainTool.cginc contains useful transforms for terrain tool shader; this function fills out the material properties necessary for those transforms to work properly.

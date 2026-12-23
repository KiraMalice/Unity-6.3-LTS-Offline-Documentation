---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayerInspector.ApplyCustomUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayerInspector.ApplyCustomUI.html"
source_sha256: 9bcdbf81fbdb00c2114254f56434cf6b374430ac48ce699182f4a56edfe12b8f
---

# [TerrainLayerInspector](TerrainLayerInspector.md).ApplyCustomUI

## Declaration

```csharp
public void ApplyCustomUI(ITerrainLayerCustomUI customUI,
Terrain terrain);
```

### Parameters

| Parameter | Description |
| --- | --- |
| customUI | The custom UI object. |
| terrain | The Terrain object. |

### Description

Applies the custom UI for the Terrain Layer object.

The custom UI object is usually the same [ShaderGUI](ShaderGUI.md) object implemented for the Terrain shader. This is because only the Terrain shader defines how to interpret data in a TerrainLayer object. To retrieve the custom UI object, cast the ShaderGUI object to the [ITerrainLayerCustomUI](ITerrainLayerCustomUI.md) interface.

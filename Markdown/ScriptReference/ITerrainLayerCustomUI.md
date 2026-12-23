---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ITerrainLayerCustomUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ITerrainLayerCustomUI.html"
source_sha256: fe037996dd77a79599335337f16d75de7898337428c333e61fe37584ef7ce9ca
---

# ITerrainLayerCustomUI

interface in
UnityEditor

## Declaration

```csharp

```

### Description

Provides an interface to display a custom [TerrainLayer](TerrainLayer.md) UI in the Terrain Layers inspector.

Implement this interface on the ShaderGUI class for your custom terrain shader. This GUI will only be displayed when you select any Terrain Layer in the Paint Texture tab with the custom shader assigned to the terrain.

### Public Methods

| Method | Description |
| --- | --- |
| [OnTerrainLayerGUI](ITerrainLayerCustomUI.OnTerrainLayerGUI.md) | Draws the custom GUI for the terrain layer. |

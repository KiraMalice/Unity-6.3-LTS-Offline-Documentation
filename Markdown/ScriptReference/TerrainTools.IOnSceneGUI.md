---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.IOnSceneGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.IOnSceneGUI.html"
source_sha256: 572eb827e850fdfde665e386b29d8f643f9918c32db34914cd546652160dd513
---

# IOnSceneGUI

interface in
UnityEditor.TerrainTools

## Declaration

```csharp

```

### Description

Interface that provides parameters and utility functions for the OnSceneGUI event of the terrain paint tools.

Additional resources: [TerrainPaintTool<T0>.OnSceneGUI](TerrainTools.TerrainPaintTool_1.OnSceneGUI.md).

### Properties

| Property | Description |
| --- | --- |
| [brushSize](TerrainTools.IOnSceneGUI-brushSize.md) | Read only. Current brush size in terrain units (equivalent size to world units). |
| [brushStrength](TerrainTools.IOnSceneGUI-brushStrength.md) | Read only. Current brush strength. |
| [brushTexture](TerrainTools.IOnSceneGUI-brushTexture.md) | Read only. Current selected brush texture. |
| [controlId](TerrainTools.IOnSceneGUI-controlId.md) | The control ID for the current Terrain Inspector. (Read Only) |
| [hitValidTerrain](TerrainTools.IOnSceneGUI-hitValidTerrain.md) | Read only. True if the mouse is over a valid Terrain object; otherwise false. |
| [raycastHit](TerrainTools.IOnSceneGUI-raycastHit.md) | Read only. The raycast result for the current mouse position. This is valid when hitValidTerrain is true. |
| [sceneView](TerrainTools.IOnSceneGUI-sceneView.md) | Read only. SceneView object. |

### Public Methods

| Method | Description |
| --- | --- |
| [Repaint](TerrainTools.IOnSceneGUI.Repaint.md) | Instructs the Editor to repaint the tool UI, the Scene view, or both. |

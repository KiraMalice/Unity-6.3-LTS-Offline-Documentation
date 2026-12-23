---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightingSettings-respectSceneVisibilityWhenBakingGI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightingSettings-respectSceneVisibilityWhenBakingGI.html"
source_sha256: 3180cc368435cd12b95afef1fbdddfc6a7ed643e9f9bd002e67b38b3c4a45671
---

# [LightingSettings](LightingSettings.md).respectSceneVisibilityWhenBakingGI

[Switch to Manual](../Manual/class-LightingSettings.md "Go to LightingSettings Component in the Manual")

## Declaration

```csharp
public bool respectSceneVisibilityWhenBakingGI;
```

### Description

When Unity is precomputing or baking Global Illumination, respect the Scene Visibility setting of a [[GameObject] with a [MeshRenderer](MeshRenderer.md) or [Terrain](Terrain.md) component.

This property requires that a [SceneView](SceneView.md) be present in the editor for it to have any effect; this includes while in [batch mode](Application-isBatchMode.md). See [EditorWindow](EditorWindow.md) and [SceneVisibilityManager](SceneVisibilityManager.md) for more information.

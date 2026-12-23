---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialEditorExtensions.PerformBumpMapCheck.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialEditorExtensions.PerformBumpMapCheck.html"
source_sha256: 3728f18f9820df2ccc759ba1360aab8e3d4e9a2e4c18d65da9c6e6f2c0d31bbb
---

**Method group is Obsolete**

# [MaterialEditorExtensions](MaterialEditorExtensions.md).PerformBumpMapCheck

## Declaration

```csharp
Obsolete 


public static void PerformBumpMapCheck(Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | The target material. |

### Description

Iterates over all the Material properties with the MaterialProperty.PropFlags.Normal flag and checks that the textures referenced by these properties are imported as [TextureImporterType.NormalMap](TextureImporterType.NormalMap.md).

For example, you can use this method in an [AssetPostprocessor](AssetPostprocessor.md) to check the Material assets that are imported as sub-assets in the resulting prefab.  
  
If the method is invoked in the normal editor workflow, for example, after adding and importing a new asset in Unity, a popup lists the textures to be fixed. You then have the choice of either fixing or ignoring them.  
  
If the method is invoked while the editor is starting or running in batch mode, the textures are automatically fixed for you.  
  
Additional resources: [TextureImporterType](TextureImporterType.md), MaterialProperty.PropFlags.

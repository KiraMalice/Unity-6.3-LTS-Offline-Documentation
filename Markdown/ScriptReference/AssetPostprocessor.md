---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.html"
source_sha256: c26f7d41f9a0f49b06231447f2fceae519bdc7726f883cc5788f78855fdc90e5
---

# AssetPostprocessor

class in
UnityEditor

## Declaration

```csharp

```

### Description

AssetPostprocessor lets you hook into the import pipeline and run scripts before or after importing assets.

During model import the functions are called in the following order:

- [OnPreprocessModel](AssetPostprocessor.OnPreprocessModel.md) is called at the very beginning and you can override [ModelImporter](ModelImporter.md) settings that are used for the whole model import process.
- After Meshes and Materials are imported, the GameObjects hierarchy is created from the imported nodes. Use [OnPostprocessMeshHierarchy](AssetPostprocessor.OnPostprocessMeshHierarchy.md) to change the hierarchy. Every GameObject that represents an imported node is given a corresponding MeshFilter, MeshRenderer, and MeshCollider component. Before assigning a Material to the MeshRenderer, the [OnAssignMaterialModel](AssetPostprocessor.OnAssignMaterialModel.md) function is invoked.
- After GameObject has initialized MeshRenderers and user data exists [OnPostprocessGameObjectWithUserProperties](AssetPostprocessor.OnPostprocessGameObjectWithUserProperties.md) is called. That happens before children GameObjects are generated.
- If animation generation was not disabled at previous stages (see [ModelImporter.generateAnimations](ModelImporter-generateAnimations.md)), then SkinnedMesh and Animations are generated. If possible, an Avatar is also created and the GameObject hierarchy is optimized. After that [OnPostprocessModel](AssetPostprocessor.OnPostprocessModel.md) is called for the root GameObject.

[OnPreprocessSpeedTree](AssetPostprocessor.OnPreprocessSpeedTree.md) and [OnPostprocessSpeedTree](AssetPostprocessor.OnPostprocessSpeedTree.md) are called on SpeedTree assets (.spm file) the same way as [OnPreprocessModel](AssetPostprocessor.OnPreprocessModel.md) and [OnPostprocessModel](AssetPostprocessor.OnPostprocessModel.md), except that the [assetImporter](AssetPostprocessor-assetImporter.md) type is [SpeedTreeImporter](SpeedTreeImporter.md).  
  
**Important:** If you change the code of an AssetPostprocessor, you should default to incrementing its version number using [GetVersion](AssetPostprocessor.GetVersion.md). For example, when there is a change to the output the AssetPostprocessor produces or the input dependencies it declares. For more information, refer to [Importer Consistency](../Manual/ImporterConsistency.md).

### Properties

| Property | Description |
| --- | --- |
| [assetImporter](AssetPostprocessor-assetImporter.md) | Reference to the asset importer. |
| [assetPath](AssetPostprocessor-assetPath.md) | The path name of the asset being imported. |
| [context](AssetPostprocessor-context.md) | The import context. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetPostprocessOrder](AssetPostprocessor.GetPostprocessOrder.md) | Returns the execution order priority for this asset postprocessor. |
| [GetVersion](AssetPostprocessor.GetVersion.md) | Returns the version of the asset postprocessor. |

### Messages

| Message | Description |
| --- | --- |
| [OnAssignMaterialModel](AssetPostprocessor.OnAssignMaterialModel.md) | Feeds a source material. |
| [OnPostprocessAllAssets](AssetPostprocessor.OnPostprocessAllAssets.md) | This is called after importing of any number of assets is complete (when the Assets progress bar has reached the end). |
| [OnPostprocessAnimation](AssetPostprocessor.OnPostprocessAnimation.md) | This function is called when an AnimationClip has finished importing. |
| [OnPostprocessAssetbundleNameChanged](AssetPostprocessor.OnPostprocessAssetbundleNameChanged.md) | Handler called when asset is assigned to a different asset bundle. |
| [OnPostprocessAudio](AssetPostprocessor.OnPostprocessAudio.md) | Add this function to a subclass to get a notification when an audio clip has completed importing. |
| [OnPostprocessCubemap](AssetPostprocessor.OnPostprocessCubemap.md) | Add this function to a subclass to get a notification just before a cubemap texture has completed importing. |
| [OnPostprocessGameObjectWithAnimatedUserProperties](AssetPostprocessor.OnPostprocessGameObjectWithAnimatedUserProperties.md) | Called when the animation curves for a custom property of type float are finished importing. |
| [OnPostprocessGameObjectWithUserProperties](AssetPostprocessor.OnPostprocessGameObjectWithUserProperties.md) | Gets called for each GameObject that had at least one user property attached to it in the imported file. |
| [OnPostprocessMaterial](AssetPostprocessor.OnPostprocessMaterial.md) | Add this function to a subclass to get a notification when a new Material is created during an import of a ModelImporter. |
| [OnPostprocessMeshHierarchy](AssetPostprocessor.OnPostprocessMeshHierarchy.md) | This function is called when a new transform hierarchy has finished importing. |
| [OnPostprocessModel](AssetPostprocessor.OnPostprocessModel.md) | Add this function to a subclass to get a notification when a model has completed importing. |
| [OnPostprocessPrefab](AssetPostprocessor.OnPostprocessPrefab.md) | Gets a notification when a Prefab completes importing. |
| [OnPostprocessSpeedTree](AssetPostprocessor.OnPostprocessSpeedTree.md) | Add this function to a subclass to get a notification when a SpeedTree asset has completed importing. |
| [OnPostprocessSprites](AssetPostprocessor.OnPostprocessSprites.md) | Add this function to a subclass to get a notification when an texture of sprite(s) has completed importing. |
| [OnPostprocessTexture](AssetPostprocessor.OnPostprocessTexture.md) | Add this function to a subclass to get a notification when a texture2D has completed importing just before Unity compresses it. |
| [OnPostprocessTexture2DArray](AssetPostprocessor.OnPostprocessTexture2DArray.md) | Add this function to a subclass to get a notification when a texture2DArray has completed importing just before Unity compresses it. |
| [OnPostprocessTexture3D](AssetPostprocessor.OnPostprocessTexture3D.md) | Add this function to a subclass to get a notification when a texture3D has completed importing just before Unity compresses it. |
| [OnPreprocessAnimation](AssetPostprocessor.OnPreprocessAnimation.md) | Add this function to a subclass to get a notification just before animation from a model (.fbx, .mb file etc.) is imported. |
| [OnPreprocessAsset](AssetPostprocessor.OnPreprocessAsset.md) | Add this function to a subclass to get a notification just before any Asset is imported. |
| [OnPreprocessAudio](AssetPostprocessor.OnPreprocessAudio.md) | Add this function to a subclass to get a notification just before an audio clip is being imported. |
| [OnPreprocessCameraDescription](AssetPostprocessor.OnPreprocessCameraDescription.md) | Add this function to a subclass to receive a notification when a camera is imported from a Model Importer. |
| [OnPreprocessLightDescription](AssetPostprocessor.OnPreprocessLightDescription.md) | Add this function to a subclass to recieve a notification when a light is imported from a Model Importer. |
| [OnPreprocessMaterialDescription](AssetPostprocessor.OnPreprocessMaterialDescription.md) | Add this function to a subclass to recieve a notification when a new material is created during the import of a ModelImporter. |
| [OnPreprocessModel](AssetPostprocessor.OnPreprocessModel.md) | Add this function to a subclass to get a notification just before a model (.fbx, .mb file etc.) is imported. |
| [OnPreprocessSpeedTree](AssetPostprocessor.OnPreprocessSpeedTree.md) | Add this function to a subclass to get a notification just before a SpeedTree asset (.spm file) is imported. |
| [OnPreprocessTexture](AssetPostprocessor.OnPreprocessTexture.md) | Add this function to a subclass to get a notification just before the texture importer is run. |

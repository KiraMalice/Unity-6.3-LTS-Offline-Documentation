---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.SketchupMaterialDescriptionPreprocessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.SketchupMaterialDescriptionPreprocessor.html"
source_sha256: 10b10e3fa324e4cc72bfe20dcfcc8508f23df5a9b36c40ca5790207ae08c8d1d
---

# SketchupMaterialDescriptionPreprocessor

class in
UnityEditor.AssetImporters

/

Inherits from:[AssetPostprocessor](AssetPostprocessor.md)

## Declaration

```csharp

```

### Description

This is a default implementation for AssetPostProcessor.OnPreprocessMaterialDescription, this implementation converts material descriptions imported from Sketchup assets into materials for the internal rendering pipeline.

### Inherited Members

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

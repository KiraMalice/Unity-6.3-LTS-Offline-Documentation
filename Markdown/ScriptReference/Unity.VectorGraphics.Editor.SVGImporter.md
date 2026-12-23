---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.Editor.SVGImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.Editor.SVGImporter.html"
source_sha256: 158040100da1ce8eafd7456769496db26d69c378f43a9d7e7f2ffd9de86961a3
---

# SVGImporter

class in
Unity.VectorGraphics.Editor

/

Inherits from:[AssetImporters.ScriptedImporter](AssetImporters.ScriptedImporter.md)

## Declaration

```csharp

```

### Description

The SVG importer class.

### Properties

| Property | Description |
| --- | --- |
| [AdvancedMode](Unity.VectorGraphics.Editor.SVGImporter.AdvancedMode.md) | Use advanced settings. |
| [Alignment](Unity.VectorGraphics.Editor.SVGImporter.Alignment.md) | The SVG sprite alignement. |
| [CustomPivot](Unity.VectorGraphics.Editor.SVGImporter.CustomPivot.md) | The custom pivot, when alignement is "Custom". |
| [FilterMode](Unity.VectorGraphics.Editor.SVGImporter.FilterMode.md) | The filter mode of the texture (only used when importing to a texture). |
| [GeneratePhysicsShape](Unity.VectorGraphics.Editor.SVGImporter.GeneratePhysicsShape.md) | Automaticallly generates a physics shape. |
| [GradientResolution](Unity.VectorGraphics.Editor.SVGImporter.GradientResolution.md) | Maximum resolution for gradient texture. |
| [KeepTextureAspectRatio](Unity.VectorGraphics.Editor.SVGImporter.KeepTextureAspectRatio.md) | The size of the texture (only used when importing to a texture). |
| [MaxCordDeviation](Unity.VectorGraphics.Editor.SVGImporter.MaxCordDeviation.md) | Distance on the cord to a straight line between two points after which more tessellation will be generated. |
| [MaxCordDeviationEnabled](Unity.VectorGraphics.Editor.SVGImporter.MaxCordDeviationEnabled.md) | Enables the "max coord deviation" constraint. |
| [MaxTangentAngle](Unity.VectorGraphics.Editor.SVGImporter.MaxTangentAngle.md) | Max tangent angle (in degrees) after which more tessellation will be generated. |
| [MaxTangentAngleEnabled](Unity.VectorGraphics.Editor.SVGImporter.MaxTangentAngleEnabled.md) | Enables the "max tangent angle" constraint. |
| [PredefinedResolutionIndex](Unity.VectorGraphics.Editor.SVGImporter.PredefinedResolutionIndex.md) | The predefined resolution used, when not in advanced mode. |
| [PreserveSVGImageAspect](Unity.VectorGraphics.Editor.SVGImporter.PreserveSVGImageAspect.md) | When importing to an SVGImage, preserves the aspect ratio of the generated sprite. |
| [ResolutionMultiplier](Unity.VectorGraphics.Editor.SVGImporter.ResolutionMultiplier.md) | An additional scale factor on the target resolution. |
| [SampleCount](Unity.VectorGraphics.Editor.SVGImporter.SampleCount.md) | The number of samples per pixel (only used when importing to a texture). |
| [SamplingStepDistance](Unity.VectorGraphics.Editor.SVGImporter.SamplingStepDistance.md) | Number of samples evaluated on paths. |
| [StepDistance](Unity.VectorGraphics.Editor.SVGImporter.StepDistance.md) | The uniform step distance used for tessellation. |
| [SvgPixelsPerUnit](Unity.VectorGraphics.Editor.SVGImporter.SvgPixelsPerUnit.md) | The number of pixels per Unity units. |
| [SvgType](Unity.VectorGraphics.Editor.SVGImporter.SvgType.md) | How the SVG file will be imported |
| [TargetResolution](Unity.VectorGraphics.Editor.SVGImporter.TargetResolution.md) | The target resolution on which this SVG is displayed. |
| [TessellationMode](Unity.VectorGraphics.Editor.SVGImporter.TessellationMode.md) | The serialization mode used when importing the SVG document. |
| [TexturedSpriteMeshType](Unity.VectorGraphics.Editor.SVGImporter.TexturedSpriteMeshType.md) | For textured sprite, the mesh type |
| [TextureHeight](Unity.VectorGraphics.Editor.SVGImporter.TextureHeight.md) | The height of the texture (only used when importing to a texture). |
| [TextureSize](Unity.VectorGraphics.Editor.SVGImporter.TextureSize.md) | The size of the texture (only used when importing to a texture with "keep aspect ratio"). |
| [TextureWidth](Unity.VectorGraphics.Editor.SVGImporter.TextureWidth.md) | The width of the texture (only used when importing to a texture). |
| [UseSVGPixelsPerUnit](Unity.VectorGraphics.Editor.SVGImporter.UseSVGPixelsPerUnit.md) | When importing as a textured sprite asset, uses the SVG size to compute the pixels per unit. |
| [ViewportOptions](Unity.VectorGraphics.Editor.SVGImporter.ViewportOptions.md) | Viewport options to use when importing the SVG document. |
| [WrapMode](Unity.VectorGraphics.Editor.SVGImporter.WrapMode.md) | The wrap mode of the texture (only used when importing to a texture). |

### Public Methods

| Method | Description |
| --- | --- |
| [OnImportAsset](Unity.VectorGraphics.Editor.SVGImporter.OnImportAsset.md) | Imports an SVG asset |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [assetBundleName](AssetImporter-assetBundleName.md) | Get or set the AssetBundle name. |
| [assetBundleVariant](AssetImporter-assetBundleVariant.md) | Get or set the AssetBundle variant. |
| [assetPath](AssetImporter-assetPath.md) | The path name of the asset for this importer. (Read Only) |
| [importSettingsMissing](AssetImporter-importSettingsMissing.md) | The value is true when no meta file is provided with the imported asset. |
| [userData](AssetImporter-userData.md) | Get or set any user data. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddRemap](AssetImporter.AddRemap.md) | Map a sub-asset from an imported asset (such as an FBX file) to an external Asset of the same type. |
| [GetExternalObjectMap](AssetImporter.GetExternalObjectMap.md) | Gets a copy of the external object map used by the AssetImporter. |
| [RemoveRemap](AssetImporter.RemoveRemap.md) | Removes an item from the map of external objects. |
| [SaveAndReimport](AssetImporter.SaveAndReimport.md) | Save asset importer settings if asset importer is dirty. |
| [SetAssetBundleNameAndVariant](AssetImporter.SetAssetBundleNameAndVariant.md) | Set the AssetBundle name and variant. |
| [SupportsRemappedAssetType](AssetImporter.SupportsRemappedAssetType.md) | Checks if the AssetImporter supports remapping the given asset type. |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |
| [SupportsRemappedAssetType](AssetImporters.ScriptedImporter.SupportsRemappedAssetType.md) | Override this method if your ScriptedImporter supports remapping specific asset types. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAtPath](AssetImporter.GetAtPath.md) | Retrieves the asset importer for the asset at path. |
| [GetImportLog](AssetImporter.GetImportLog.md) | Retrieves logs generated during the import of the asset at path. |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |

### Messages

| Message | Description |
| --- | --- |
| [GatherDependenciesFromSourceFile](AssetImporters.ScriptedImporter.GatherDependenciesFromSourceFile.md) | A static callback that you can implement to set up artifact dependencies to other Assets, and optimize the order your assets are imported. |
| [OnValidate](AssetImporters.ScriptedImporter.OnValidate.md) | This function is called when the importer is loaded or a value is changed in the Inspector. |
| [Reset](AssetImporters.ScriptedImporter.Reset.md) | Reset to default values. |

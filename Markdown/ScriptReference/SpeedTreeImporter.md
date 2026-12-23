---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTreeImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTreeImporter.html"
source_sha256: 85a2605f72bef0237c8fd7e139d5d301d3476b96bf5fd8db551b1ded0aa519b1
---

# SpeedTreeImporter

class in
UnityEditor

/

Inherits from:[AssetImporter](AssetImporter.md)

[Switch to Manual](../Manual/class-SpeedTreeImporter.md "Go to SpeedTreeImporter Component in the Manual")

## Declaration

```csharp

```

### Description

AssetImporter for importing SpeedTree model assets.

### Static Properties

| Property | Description |
| --- | --- |
| [windQualityNames](SpeedTreeImporter-windQualityNames.md) | Gets an array of name strings for wind quality value. |

### Properties

| Property | Description |
| --- | --- |
| [alphaTestRef](SpeedTreeImporter-alphaTestRef.md) | Gets and sets a default alpha test reference values. |
| [animateCrossFading](SpeedTreeImporter-animateCrossFading.md) | Indicates if the cross-fade LOD transition, applied to the last mesh LOD and the billboard, should be animated. |
| [bestWindQuality](SpeedTreeImporter-bestWindQuality.md) | Returns the best-possible wind quality on this asset (configured in SpeedTree modeler). |
| [billboardTransitionCrossFadeWidth](SpeedTreeImporter-billboardTransitionCrossFadeWidth.md) | Proportion of the last 3D mesh LOD region width which is used for cross-fading to billboard tree. |
| [castShadows](SpeedTreeImporter-castShadows.md) | Gets and sets an array of booleans to enable shadow casting for each LOD. |
| [castShadowsByDefault](SpeedTreeImporter-castShadowsByDefault.md) | Gets and sets a boolean to toggle whether the imported SpeedTree casts shadows. |
| [defaultBillboardShader](SpeedTreeImporter-defaultBillboardShader.md) | Returns the default SpeedTree billboard shader for the active render pipeline, or null if the asset is a SpeedTree v8 asset. |
| [defaultShader](SpeedTreeImporter-defaultShader.md) | Returns the default SpeedTree shader for the active render pipeline (either v7 or v8 according to the asset version). |
| [enableBump](SpeedTreeImporter-enableBump.md) | Gets and sets an array of booleans to enable normal mapping for each LOD. |
| [enableBumpByDefault](SpeedTreeImporter-enableBumpByDefault.md) | Gets and sets a boolean to enable normal mapping on the imported SpeedTree model. |
| [enableHue](SpeedTreeImporter-enableHue.md) | Gets and sets an array of booleans to enable hue variation effect for each LOD. |
| [enableHueByDefault](SpeedTreeImporter-enableHueByDefault.md) | Gets and sets a boolean to enable hue variation effect on the imported SpeedTree model. |
| [enableSettingOverride](SpeedTreeImporter-enableSettingOverride.md) | Gets and sets an array of booleans to customize importer settings for a specific LOD. |
| [enableSmoothLODTransition](SpeedTreeImporter-enableSmoothLODTransition.md) | Enables smooth LOD transitions. |
| [enableSubsurface](SpeedTreeImporter-enableSubsurface.md) | Gets and sets an array of booleans to enable the subsurface scattering effect for each LOD (affects only SpeedTree v8 assets). |
| [enableSubsurfaceByDefault](SpeedTreeImporter-enableSubsurfaceByDefault.md) | Gets and sets a boolean to enable the subsurface scattering effect for the SpeedTree asset (affects only SpeedTree v8 assets). |
| [fadeOutWidth](SpeedTreeImporter-fadeOutWidth.md) | Proportion of the billboard LOD region width which is used for fading out the billboard. |
| [generateColliders](SpeedTreeImporter-generateColliders.md) | Gets and sets the boolean to toggle collider object generation during import. |
| [generateRigidbody](SpeedTreeImporter-generateRigidbody.md) | Gets and sets the boolean to toggle Rigidbody generation during import. |
| [hasBillboard](SpeedTreeImporter-hasBillboard.md) | Tells if there is a billboard LOD. |
| [hasImported](SpeedTreeImporter-hasImported.md) | Tells if the SPM file has been previously imported. |
| [hueVariation](SpeedTreeImporter-hueVariation.md) | Gets and sets a default hue variation color and amount (in alpha). |
| [isV8](SpeedTreeImporter-isV8.md) | Returns true if the asset is a SpeedTree v8 asset. |
| [LODHeights](SpeedTreeImporter.LODHeights.md) | Gets and sets an array of floats of each LOD's screen height value. |
| [mainColor](SpeedTreeImporter-mainColor.md) | Gets and sets a default main color. |
| [materialFolderPath](SpeedTreeImporter-materialFolderPath.md) | Returns the folder path where generated materials will be placed in. |
| [materialLocation](SpeedTreeImporter-materialLocation.md) | Material import location options. |
| [receiveShadows](SpeedTreeImporter-receiveShadows.md) | Gets and sets an array of booleans to enable shadow receiving for each LOD. |
| [receiveShadowsByDefault](SpeedTreeImporter-receiveShadowsByDefault.md) | Gets and sets a boolean to enable whether the SpeedTree asset receives shadows from other objects in your scene. |
| [scaleFactor](SpeedTreeImporter-scaleFactor.md) | How much to scale the tree model compared to what is in the imported SpeedTree model file. |
| [selectedWindQuality](SpeedTreeImporter-selectedWindQuality.md) | Gets and sets an integer corresponding to the SpeedTreeWind enum values. The value is clamped by SpeedTreeImporter.bestWindQuality internally. |
| [useLightProbes](SpeedTreeImporter-useLightProbes.md) | Gets and sets an array of booleans to enable Light Probe lighting for each LOD. |
| [useLightProbesByDefault](SpeedTreeImporter-useLightProbesByDefault.md) | Gets and sets a boolean to enable light probe lighting for the imported SpeedTree model. |
| [windQualities](SpeedTreeImporter-windQualities.md) | Gets and sets an array of integers of the wind qualities on each LOD. Values will be clamped by SpeedTreeImporter.bestWindQuality internally. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SpeedTreeImporter](SpeedTreeImporter-ctor.md) | Construct a new SpeedTreeImporter object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GenerateMaterials](SpeedTreeImporter.GenerateMaterials.md) | Generates all necessary materials under materialFolderPath. If Version Control is enabled please first check out the folder. |
| [SearchAndRemapMaterials](SpeedTreeImporter.SearchAndRemapMaterials.md) | Search the project for matching materials and use them instead of the internal materials. |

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

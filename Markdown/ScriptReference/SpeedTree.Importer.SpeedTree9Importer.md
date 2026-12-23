---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTree.Importer.SpeedTree9Importer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTree.Importer.SpeedTree9Importer.html"
source_sha256: 0e89b6f7c9760f768092c36efdd7f3452fe3d8cb026f06cb21d689722e10ee3f
---

# SpeedTree9Importer

class in
UnityEditor.SpeedTree.Importer

/

Inherits from:[AssetImporters.ScriptedImporter](AssetImporters.ScriptedImporter.md)

## Declaration

```csharp

```

### Description

Represents the SpeedTree 9 asset importer, providing methods for processing and post-processing SpeedTree assets during import.

### Constructors

| Constructor | Description |
| --- | --- |
| [SpeedTree9Importer](SpeedTree.Importer.SpeedTree9Importer-ctor.md) | Initializes a new instance of the SpeedTree9Importer with default values. |

### Delegates

| Delegate | Description |
| --- | --- |
| [OnAssetPostProcess](SpeedTree.Importer.SpeedTree9Importer.OnAssetPostProcess.md) | Called after a SpeedTree asset has been processed during import. Handles post-processing tasks specific to SpeedTree assets. |
| [OnCustomEditorSettings](SpeedTree.Importer.SpeedTree9Importer.OnCustomEditorSettings.md) | The method to handle custom editor settings related to rendering pipelines. This method is designed for exposing custom properties per pipeline, such as the Diffuse Profile for High Definition Render Pipeline (HDRP). |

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
| [OnImportAsset](AssetImporters.ScriptedImporter.OnImportAsset.md) | This method must be overriden by the derived class and is called by the Asset pipeline to import files. |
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

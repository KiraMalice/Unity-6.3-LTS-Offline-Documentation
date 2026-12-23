---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter.html"
source_sha256: b0af49230e7f83a5ac61ac1f245165db6041856d8d1aed52e29ec0f31fc39373
---

# PluginImporter

class in
UnityEditor

/

Inherits from:[AssetImporter](AssetImporter.md)

## Declaration

```csharp

```

### Description

Represents a plugin importer.

### Properties

| Property | Description |
| --- | --- |
| [DefineConstraints](PluginImporter.DefineConstraints.md) | Allows you to specify a list of #define directives which controls whether your plug-in should be included. |
| [isNativePlugin](PluginImporter-isNativePlugin.md) | Is plugin native or managed? Note: C++ libraries with CLR support are treated as native plugins, because Unity cannot load such libraries. You can still access them via P/Invoke. |
| [isPreloaded](PluginImporter-isPreloaded.md) | Is a native plugin loaded during startup or on demand? |

### Constructors

| Constructor | Description |
| --- | --- |
| [PluginImporter](PluginImporter-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearSettings](PluginImporter.ClearSettings.md) | Clear all plugin settings and set the compatability with Any Platform to true. |
| [GetCompatibleWithAnyPlatform](PluginImporter.GetCompatibleWithAnyPlatform.md) | Checks whether a plugin is flagged as being compatible with Any Platform. |
| [GetCompatibleWithEditor](PluginImporter.GetCompatibleWithEditor.md) | Is plugin compatible with editor. |
| [GetCompatibleWithPlatform](PluginImporter.GetCompatibleWithPlatform.md) | Is plugin compatible with specified platform. |
| [GetEditorData](PluginImporter.GetEditorData.md) | Returns editor specific data for specified key. |
| [GetExcludeEditorFromAnyPlatform](PluginImporter.GetExcludeEditorFromAnyPlatform.md) | Is Editor excluded when Any Platform is set to true. |
| [GetExcludeFromAnyPlatform](PluginImporter.GetExcludeFromAnyPlatform.md) | Is platform excluded when Any Platform set to true. |
| [GetIcon](PluginImporter.GetIcon.md) | Gets the custom icon to associate with a MonoScript at import time. |
| [GetIsOverridable](PluginImporter.GetIsOverridable.md) | Identifies whether or not this plugin will be overridden if a plugin of the same name is placed in your project folder. |
| [GetPlatformData](PluginImporter.GetPlatformData.md) | Get platform specific data. |
| [SetCompatibleWithAnyPlatform](PluginImporter.SetCompatibleWithAnyPlatform.md) | Sets compatibility with Any Platform. |
| [SetCompatibleWithEditor](PluginImporter.SetCompatibleWithEditor.md) | Sets compatibility with any editor. |
| [SetCompatibleWithPlatform](PluginImporter.SetCompatibleWithPlatform.md) | Sets compatibility with the specified platform. |
| [SetEditorData](PluginImporter.SetEditorData.md) | Sets editor specific data. |
| [SetExcludeEditorFromAnyPlatform](PluginImporter.SetExcludeEditorFromAnyPlatform.md) | Exclude Editor from compatible platforms when Any Platform is set to true. |
| [SetExcludeFromAnyPlatform](PluginImporter.SetExcludeFromAnyPlatform.md) | Exclude platform from compatible platforms when Any Platform is set to true. |
| [SetIcon](PluginImporter.SetIcon.md) | Sets the custom icon to associate with a MonoScript imported by a managed plugin. |
| [SetIncludeInBuildDelegate](PluginImporter.SetIncludeInBuildDelegate.md) | Sets the delegate function to be called by ShouldIncludeInBuild. |
| [SetPlatformData](PluginImporter.SetPlatformData.md) | Sets platform specific data. |
| [ShouldIncludeInBuild](PluginImporter.ShouldIncludeInBuild.md) | Identifies whether or not this plugin should be included in the current build target. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetAllImporters](PluginImporter.GetAllImporters.md) | Returns all plugin importers for all platforms. |
| [GetImporters](PluginImporter.GetImporters.md) | Returns all plugin importers for specfied platform. |

### Delegates

| Delegate | Description |
| --- | --- |
| [IncludeInBuildDelegate](PluginImporter.IncludeInBuildDelegate.md) | Delegate to be used with SetIncludeInBuildDelegate. |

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

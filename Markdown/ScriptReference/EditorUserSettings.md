---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUserSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUserSettings.html"
source_sha256: b67b6e127b8ae44ba29b5d7367cc8d14d84d33b95be7c55f9b296ac992bd3584
---

# EditorUserSettings

class in
UnityEditor

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

Class for accessing and modifying Editor user settings related to version control and asset import.

Use the properties of this class to define local Editor user settings, which you can exclude from version control.

### Static Properties

| Property | Description |
| --- | --- |
| [allowAsyncStatusUpdate](EditorUserSettings-allowAsyncStatusUpdate.md) | Allow version control status updates to be performed asynchronously. |
| [artifactGarbageCollection](EditorUserSettings-artifactGarbageCollection.md) | Control whether artifact garbage collection is performed when the Editor starts up. |
| [AutomaticAdd](EditorUserSettings.AutomaticAdd.md) | Automatically add new assets to version control when they are created or imported. |
| [autoRevertUnchangedFiles](EditorUserSettings-autoRevertUnchangedFiles.md) | Automatically reverts files that were checked out during asset import but have no actual content changes. |
| [compressAssetsOnImport](EditorUserSettings-compressAssetsOnImport.md) | Enable or disable texture compression during asset import. |
| [desiredImportWorkerCount](EditorUserSettings-desiredImportWorkerCount.md) | The desired number of processes to use when importing assets, during an Asset Database refresh. |
| [hierarchyOverlayIcons](EditorUserSettings-hierarchyOverlayIcons.md) | Display version control status icons in the Hierarchy window. |
| [idleImportWorkerShutdownDelayMilliseconds](EditorUserSettings-idleImportWorkerShutdownDelayMilliseconds.md) | Time in milliseconds that the Editor waits before shutting down idle import workers. |
| [otherOverlayIcons](EditorUserSettings-otherOverlayIcons.md) | Display version control status icons in windows other than the Project and Hierarchy windows. |
| [overlayIcons](EditorUserSettings-overlayIcons.md) | Display version control status icons in the Project window. |
| [overwriteFailedCheckoutAssets](EditorUserSettings-overwriteFailedCheckoutAssets.md) | Automatically overwrite assets that failed to checkout from version control when saving or importing. |
| [scanLocalPackagesOnConnect](EditorUserSettings-scanLocalPackagesOnConnect.md) | Enable or disable scanning of local packages when connecting to the Package Manager. |
| [semanticMergeMode](EditorUserSettings-semanticMergeMode.md) | Defines the semantic merge mode used by the version control system. |
| [showFailedCheckout](EditorUserSettings-showFailedCheckout.md) | Display assets that failed to checkout from version control with a special icon in the Project window. |
| [standbyImportWorkerCount](EditorUserSettings-standbyImportWorkerCount.md) | Number of import workers that the import pipeline will keep standby for future imports. |
| [WorkOffline](EditorUserSettings.WorkOffline.md) | Enable or disable working offline with version control. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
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

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundleManifest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundleManifest.html"
source_sha256: 8820360c31abbf55c19ddc2493097bebbfd04e14b0d73b048927c742ed26146e
---

# AssetBundleManifest

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.AssetBundleModule](UnityEngine.AssetBundleModule.md)

## Declaration

```csharp

```

### Description

Manifest for all the AssetBundles in the build.

Additional resources: [BuildPipeline.BuildAssetBundles](BuildPipeline.BuildAssetBundles.md), [AssetBundle.GetAllAssetNames](AssetBundle.GetAllAssetNames.md)

### Public Methods

| Method | Description |
| --- | --- |
| [GetAllAssetBundles](AssetBundleManifest.GetAllAssetBundles.md) | Get all the AssetBundles in the manifest. |
| [GetAllAssetBundlesWithVariant](AssetBundleManifest.GetAllAssetBundlesWithVariant.md) | Get all the AssetBundles with variant in the manifest. |
| [GetAllDependencies](AssetBundleManifest.GetAllDependencies.md) | Get all the dependent AssetBundles for the given AssetBundle. |
| [GetAssetBundleHash](AssetBundleManifest.GetAssetBundleHash.md) | Get the hash for the given AssetBundle. |
| [GetDirectDependencies](AssetBundleManifest.GetDirectDependencies.md) | Get the direct dependent AssetBundles for the given AssetBundle. |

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

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetBundle.LoadAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetBundle.LoadAsset.html"
source_sha256: 0219e86be7a710614f51435a3694fdd375c84585fc1250084f6c0758637c02f8
---

# [AssetBundle](AssetBundle.md).LoadAsset

## Declaration

```csharp
public Object LoadAsset(string name);
```

## Declaration

```csharp
public Object LoadAsset(string name,
Type type);
```

## Declaration

```csharp
public T LoadAsset(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the Asset. For the most precise matching this should be the relative path of the Asset that was built into the AssetBundle, including the file extension. The relative path and file extension are optional, and Assets can be found and loaded based on the filename alone. However this opens the potential for unexpected results if the filename is not unique within the AssetBundle. At build time it is also possible to specify a name for the Asset using [AssetBundleBuild.addressableNames](AssetBundleBuild-addressableNames.md). In that case that specified name will be expected to load the Asset instead of the Asset path. |
| type | The provided type will be checked against the Asset's main object, and if that is not compatible it will be matched against visible objects within the Asset. Not all nested objects are visible, for example this will not work to directly retrieve a Transform, MonoBehaviour or other Component. In cases where there are multiple matches for the name argument, the requested type can determine which Asset to load. |

### Description

Synchronously loads an Asset from the AssetBundle.

The LoadAsset<T> signature is recommended, so that the requested type is explicit and no type casting is necessary.   
   
When the signature without type is used the main object of the matching Asset is returned. For example when loading a Prefab this will return the root GameObject.   
   
Note: For Scenes inside AssetBundles call [SceneManager.LoadScene](SceneManagement.SceneManager.LoadScene.md) instead of this method.

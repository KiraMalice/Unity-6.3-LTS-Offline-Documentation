---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Resources.LoadAssetAtPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Resources.LoadAssetAtPath.html"
source_sha256: cca646d98f36e12a1d3978088dc1eace63194e2aa3b8c3c8d1a248ef7b6f51d0
---

**Removed**

# [Resources](Resources.md).LoadAssetAtPath

## Declaration

```csharp
Obsolete 


public static Object LoadAssetAtPath(string assetPath,
Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Pathname of the target asset. |
| type | Type filter for objects returned. |

### Description

Returns a resource at an asset path (Editor Only).

This function always return null in the standalone player or web player.
This is useful for quickly accessing an asset for use in the editor only.  
  
**Note:** All asset names and paths in Unity use forward slashes, paths using backslashes will **not** work.  
This returns only asset object that is visible in the Project view.  
  
Resources.LoadAssetAtPath is deprecated. Use [AssetDatabase.LoadAssetAtPath](AssetDatabase.LoadAssetAtPath.md) instead.  
  
Note that web player is not supported from 5.4.0 onwards.

---

## Declaration

```csharp
Obsolete 


public static T LoadAssetAtPath(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Pathname of the target asset. |

### Description

Returns a resource at an asset path (Editor Only).

This function always return null in the standalone player or web player.
This is useful for quickly accessing an asset for use in the editor only.  
  
**Note:** All asset names and paths in Unity use forward slashes, paths using backslashes will **not** work.  
This returns only asset object that is visible in the Project view.  
  
Note that web player is not supported from 5.4.0 onwards.

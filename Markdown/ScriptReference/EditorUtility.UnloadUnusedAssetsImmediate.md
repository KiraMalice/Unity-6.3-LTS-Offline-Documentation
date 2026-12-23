---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.UnloadUnusedAssetsImmediate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.UnloadUnusedAssetsImmediate.html"
source_sha256: 1ef77a903b148d5bd567cabebfe1f6457cd63ffc56ae8fa36d9672dc1342c1af
---

# [EditorUtility](EditorUtility.md).UnloadUnusedAssetsImmediate

## Declaration

```csharp
public static void UnloadUnusedAssetsImmediate();
```

## Declaration

```csharp
public static void UnloadUnusedAssetsImmediate(bool includeMonoReferencesAsRoots);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includeMonoReferencesAsRoots | When true, this method does not unload assets referenced by script properties and static variables. |

### Description

Unloads assets that are not used.

An asset is deemed to be unused if it isn't reached after walking the whole game object hierarchy, including script components. Static variables are also examined.  
  
Set the `includeMonoReferencesAsRoots` parameter to false to ignore asset references from script properties and static variables. The unloaded assets load again on first use. This parameter is true by default.  
  
This method differs from [Resources.UnloadUnusedAssets](Resources.UnloadUnusedAssets.md) in that it will wait for asset garbage collection to finish before returning.  
  
Additional resources: [Resources.UnloadUnusedAssets](Resources.UnloadUnusedAssets.md).

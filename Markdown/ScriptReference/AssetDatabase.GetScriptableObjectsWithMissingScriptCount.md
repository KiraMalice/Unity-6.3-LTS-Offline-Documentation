---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetScriptableObjectsWithMissingScriptCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetScriptableObjectsWithMissingScriptCount.html"
source_sha256: 10927d7026afc93e0cc1d1a34499b5bd5af8e40c90ead266a1980bd5eab855b7
---

# [AssetDatabase](AssetDatabase.md).GetScriptableObjectsWithMissingScriptCount

## Declaration

```csharp
public static int GetScriptableObjectsWithMissingScriptCount(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | The path to the asset file to check. |

### Returns

**int**
The number of ScriptableObject instances in the file which are missing their associated scripts.

### Description

Checks how many unloadable ScriptableObject instances are present in the specified asset.

If you delete the script which defines a type of ScriptableObject, all instances of that ScriptableObject in your assets become unloadable.
This also happens if you move or rename the script outside of Unity without also moving or renaming the script's .meta file accordingly.
This method allows you to check whether an asset contains any such unloadable ScriptableObject instances due to missing scripts.
You can remove unloadable ScriptableObject instances from your assets by using [AssetDatabase.RemoveScriptableObjectsWithMissingScript](AssetDatabase.RemoveScriptableObjectsWithMissingScript.md).  
  
Note: This function can only be used with [native asset files](AssetDatabase.IsNativeAsset.md). If you pass a non-native asset file, it will throw an exception.  
  
Additional resources: [AssetDatabase.RemoveScriptableObjectsWithMissingScript](AssetDatabase.RemoveScriptableObjectsWithMissingScript.md), [GameObjectUtility.GetMonoBehavioursWithMissingScriptCount](GameObjectUtility.GetMonoBehavioursWithMissingScriptCount.md).

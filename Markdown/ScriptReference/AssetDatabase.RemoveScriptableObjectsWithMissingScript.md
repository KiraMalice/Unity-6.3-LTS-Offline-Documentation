---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RemoveScriptableObjectsWithMissingScript.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RemoveScriptableObjectsWithMissingScript.html"
source_sha256: a3b8c1ebb5f04863cb8e157ef95a4790af646d751d4f3dde585b4b2731db4b3b
---

# [AssetDatabase](AssetDatabase.md).RemoveScriptableObjectsWithMissingScript

## Declaration

```csharp
public static int RemoveScriptableObjectsWithMissingScript(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | The path to the asset file to check. |

### Returns

**int**
The number of ScriptableObject-derived objects in the file which were removed.

### Description

Removes any ScriptableObject instances from the given asset file which cannot be loaded because their scripts could not be found.

If you delete the script which defines a type of ScriptableObject, all instances of that ScriptableObject in your assets become unloadable.
This also happens if you move or rename the script outside of Unity without also moving or renaming the script's .meta file accordingly.
This method allows you to remove any such unloadable ScriptableObject instances from an asset.
You can check whether there are unloadable ScriptableObject instances in your assets without removing them, by using [AssetDatabase.GetScriptableObjectsWithMissingScriptCount](AssetDatabase.GetScriptableObjectsWithMissingScriptCount.md).  
  
Note: This function can only be used with [native asset files](AssetDatabase.IsNativeAsset.md). If you pass a non-native asset file, it will throw an exception.  
  
You must call [AssetDatabase.SaveAssets](AssetDatabase.SaveAssets.md) to save the changes to your asset, after using this method.  
  
Additional resources: [AssetDatabase.GetScriptableObjectsWithMissingScriptCount](AssetDatabase.GetScriptableObjectsWithMissingScriptCount.md), [GameObjectUtility.RemoveMonoBehavioursWithMissingScript](GameObjectUtility.RemoveMonoBehavioursWithMissingScript.md).

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.SaveAssetIfDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.SaveAssetIfDirty.html"
source_sha256: 0bc037f32ce52c13a63cd0e6206d458fd865315c239b3b30d00c8399ead95bac
---

# [AssetDatabase](AssetDatabase.md).SaveAssetIfDirty

## Declaration

```csharp
public static void SaveAssetIfDirty(Object obj);
```

## Declaration

```csharp
public static void SaveAssetIfDirty(GUID guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | The asset object to be saved, if dirty. |
| guid | The GUID of the asset to be saved, if dirty. |

### Description

Writes all unsaved changes to the specified asset to disk.

This function is similar to [SaveAssets](AssetDatabase.SaveAssets.md), and likewise should not be called during serialization.  
  
It does not invoke [AssetModificationProcessor.OnWillSaveAssets](AssetModificationProcessor.OnWillSaveAssets.md), as the asset is directly specified.

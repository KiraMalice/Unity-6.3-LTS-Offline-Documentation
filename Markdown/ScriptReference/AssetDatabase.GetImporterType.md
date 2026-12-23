---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetImporterType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetImporterType.html"
source_sha256: ea626ba20f5f6d604a6e4da15dd1df8c262cd56e3328bfe6f0798163ac371a2b
---

# [AssetDatabase](AssetDatabase.md).GetImporterType

## Declaration

```csharp
public static Type GetImporterType(GUID guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | GUID of the asset to get the importer type from. |

### Returns

**Type**
Returns the type of the importer associated with the given asset.

### Description

Returns the type of importer associated with an asset without loading the asset.

This method allows you to determine which importer is associated with an asset. This method is more efficient than [AssetImporter.GetAtPath](AssetImporter.GetAtPath.md), which also loads the object. If you need to check a large number of asset importers at once, you should use the batch version of this method [AssetDatabase.GetImporterTypes](AssetDatabase.GetImporterTypes.md).

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples
{
    [MenuItem("AssetDatabase/GetMatchingAssetType")]
    public static void GetMatchingAssetType()
    {
        var matchingAssets = AssetDatabase.FindAssets("Powerup");
        var matchingAssetGuid = new GUID(matchingAssets[0]);
        Debug.Log($"Importer type: {AssetDatabase.GetImporterType(matchingAssetGuid)}");
    }
}
```

---

## Declaration

```csharp
public static Type GetImporterType(string assetPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPath | Path of asset to get importer Type from. |

### Returns

**Type**
Returns the type of the importer associated with the given asset.

### Description

Returns the type of the importer associated with an asset without loading the asset.

The asset path you provide should be relative to the project folder root. For example, "Assets/MyTextures/hello.png". This method allows you to determine which importer is associated with an asset. This method is more efficient than [AssetImporter.GetAtPath](AssetImporter.GetAtPath.md), which also loads the object. If you need to check a large number of asset importers at once, you should use the batch version of this method [AssetDatabase.GetImporterTypes](AssetDatabase.GetImporterTypes.md).

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples
{
    [MenuItem("AssetDatabase/GetImporterTypeOfSelectedObject")]
    public static void GetImporterTypeOfSelectedObject()
    {
        var selectedObject = Selection.activeObject;
        var objectPath = AssetDatabase.GetAssetPath(selectedObject);
        Debug.Log($"Importer type: {AssetDatabase.GetImporterType(objectPath)}");
    }
}
```

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetImporterTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetImporterTypes.html"
source_sha256: 1107bdcb21cd1f77ddb6181bc80ee1fefe95449defb4e93944747eb0367b106b
---

# [AssetDatabase](AssetDatabase.md).GetImporterTypes

## Declaration

```csharp
public static Type[] GetImporterTypes(ReadOnlySpan<GUID> guids);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guids | Array of asset GUIDs to check. |

### Returns

**Type[]**
Returns the importer type for each asset in the array.

### Description

Returns the types of importers associated with the specified array of assets, without loading those assets.

This method is a batch version of [AssetDatabase.GetImporterType](AssetDatabase.GetImporterType.md). Use this method if you need to check a large number of asset importers at once.
**Note**: GUID Arrays can be implicitly cast to ReadOnlySpan, see example for usage.

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples
{
    [MenuItem("AssetDatabase/GetMatchingAssetTypes")]
    public static void GetMatchingAssetTypes()
    {
        var matchingAssets = AssetDatabase.FindAssets("Powerup");
        GUID[] guids = new GUID[matchingAssets.Length];

        for(int i = 0; i < guids.Length; ++i)
        {
            guids[i] = new GUID(matchingAssets[i]);
        }

        var matchingTypes = AssetDatabase.GetImporterTypes(guids);

        foreach (var curType in matchingTypes)
        {
            Debug.Log($"Importer type: {curType}");
        }
    }
}
```

---

## Declaration

```csharp
public static Type[] GetImporterTypes(string[] paths);
```

### Parameters

| Parameter | Description |
| --- | --- |
| paths | Array of asset paths to check. |

### Returns

**Type[]**
Returns the importer type for each asset in the array.

### Description

Returns the types of importers associated with the specified array of assets, without loading those assets.

The asset paths you provide should be relative to the project folder root. For example, "Assets/MyTextures/hello.png". This method is a batch version of [AssetDatabase.GetImporterType](AssetDatabase.GetImporterType.md). Use this method if you need to check a large number of asset importers at once.

```csharp
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples
{
    [MenuItem("AssetDatabase/GetImporterTypeOfSelectedObjects")]
    public static void GetImporterTypeOfSelectedObjects()
    {
        var selectedObjects = Selection.objects;
        string[] paths = new string[selectedObjects.Length];

        for (int i = 0; i < paths.Length; ++i)
        {
            paths[i] = AssetDatabase.GetAssetPath(selectedObjects[i]);
        }

        var selectedObjectTypes = AssetDatabase.GetImporterTypes(paths);

        foreach (var curType in selectedObjectTypes)
        {
            Debug.Log($"Importer type: {curType}");
        }
    }
}
```

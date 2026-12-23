---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ExportPackage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ExportPackage.html"
source_sha256: 3e56edbfad5e1abd6d3e10b6ce8dfd02163fbe0a4a09e0aa86a43821f7b2bf09
---

# [AssetDatabase](AssetDatabase.md).ExportPackage

## Declaration

```csharp
public static void ExportPackage(string assetPathName,
string fileName);
```

## Declaration

```csharp
public static void ExportPackage(string assetPathName,
string fileName,
ExportPackageOptions flags);
```

## Declaration

```csharp
public static void ExportPackage(string[] assetPathNames,
string fileName,
ExportPackageOptions flags = ExportPackageOptions.Default);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assetPathNames | An array of asset paths to export. |
| fileName | The file path to create a new unitypackage file at. |
| flags | Options for how Unity exports a package. |
| assetPathName | The path of an asset to export. |

### Description

Exports the assets identified by `assetPathNames` to a unitypackage file in `fileName`.

Additional resources: [ExportPackageOptions](ExportPackageOptions.md) for information on how you can affect what gets exported.

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Export")]
    static void Export()
    {
        var exportedPackageAssetList = new List<string>();
        //Find all shaders that have "Surface" in their names and add them to the list
        foreach (var guid in AssetDatabase.FindAssets("t:Shader Surface", new []{"Assets/Shaders"}))
        {
            var path = AssetDatabase.GUIDToAssetPath(guid);
            exportedPackageAssetList.Add(path);
        }

        //Add Prefabs folder into the asset list
        exportedPackageAssetList.Add("Assets/Prefabs");
        //Export Shaders and Prefabs with their dependencies into a .unitypackage
        AssetDatabase.ExportPackage(exportedPackageAssetList.ToArray(), "ShadersAndPrefabsWithDependencies.unitypackage",
            ExportPackageOptions.Recurse | ExportPackageOptions.IncludeDependencies);
    }
}
```

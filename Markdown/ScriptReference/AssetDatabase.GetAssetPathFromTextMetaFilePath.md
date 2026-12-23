---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetAssetPathFromTextMetaFilePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetAssetPathFromTextMetaFilePath.html"
source_sha256: 8d15fded7eab8ebcd28dced57055ffb157c31f9cc3f25e566a4af1d0019b33dc
---

# [AssetDatabase](AssetDatabase.md).GetAssetPathFromTextMetaFilePath

## Declaration

```csharp
public static string GetAssetPathFromTextMetaFilePath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The .meta file name. |

### Description

Gets the path to the asset file associated with a text .meta file.

```csharp
using System.IO;
using UnityEditor;
using UnityEngine;

 public class AssetDatabaseExamples : MonoBehaviour
 {
     [MenuItem("AssetDatabase/Get All Assets With Meta File")]
     static void GetAllAssetsWithMetaFiles()
     {
         var files = Directory.GetFiles("Assets/", "*.meta", SearchOption.AllDirectories);

         foreach (var file in files)
         {
             var path = AssetDatabase.GetAssetPathFromTextMetaFilePath(file);
             Debug.Log(path);
         }
     }
 }
```

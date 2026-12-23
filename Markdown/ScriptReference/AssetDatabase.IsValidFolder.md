---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.IsValidFolder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.IsValidFolder.html"
source_sha256: cad4b94ec9e3322318909b197e30f55635ecb4c82095b6b2414b18619c787087
---

# [AssetDatabase](AssetDatabase.md).IsValidFolder

## Declaration

```csharp
public static bool IsValidFolder(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path to the folder. |

### Returns

**bool**
Returns true if the folder exists.

### Description

Given a path to a folder, returns true if it exists, false otherwise.

The given path is relative to the project folder.  
The Assets folder and all its subfolders are considered valid. While the Packages folder itself is not a valid folder, its subfolders are.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Create Folder Structure")]
    static void CreateFolderStructure()
    {
        var folderList = new List<string> { "Animations", "Textures", "Materials", "Prefabs", "Resources", "Scripts" };

        //Check if folder exists with IsValidFolder if it doesn't create it
        foreach (var folder in folderList)
        {
            if (AssetDatabase.IsValidFolder($"Assets/{folder}")) continue;
            AssetDatabase.CreateFolder("Assets", folder);
        }
    }
}
```

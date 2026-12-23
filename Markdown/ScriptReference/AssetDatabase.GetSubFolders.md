---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GetSubFolders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GetSubFolders.html"
source_sha256: 985f73a19a7e07aba09fb93aa9b444ef55bda640ae2a209e29f93f2de7f4bda0
---

# [AssetDatabase](AssetDatabase.md).GetSubFolders

## Declaration

```csharp
public static string[] GetSubFolders(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The path of a directory in the Assets folder relative to the project folder root. |

### Returns

**string[]**
Returns an array of the folder's subdirectories.

### Description

Obtains the subdirectories of a given directory in the Assets folder.

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Get Folder List")]
    static void SubFolderExample()
    {
        //This method prints out the entire folder list of a project into the console
        var folders = AssetDatabase.GetSubFolders("Assets");
        foreach (var folder in folders)
        {
            Recursive(folder);
        }
    }

    static void Recursive(string folder)
    {
        Debug.Log(folder);
        var folders = AssetDatabase.GetSubFolders(folder);
        foreach (var fld in folders)
        {
            Recursive(fld);
        }
    }
}
```

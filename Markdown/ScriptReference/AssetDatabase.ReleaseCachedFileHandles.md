---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ReleaseCachedFileHandles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ReleaseCachedFileHandles.html"
source_sha256: dc89cf641268970d28d6b53c348507b4f9681a792e301ce080a2b734e5972c9e
---

# [AssetDatabase](AssetDatabase.md).ReleaseCachedFileHandles

## Declaration

```csharp
public static void ReleaseCachedFileHandles();
```

### Description

Calling this function will release file handles internally cached by Unity. This allows modifying asset or meta files safely thus avoiding potential file sharing IO errors.

```csharp
using System.IO;
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    //Replace meta file information
    [MenuItem("AssetDatabase/Release Cached File Handles Example")]
    public static void ReleaseCachedFileHandlesExample()
    {
        //Read and store meta information that will be replacing the meta file
        var metaContent = File.ReadAllText("NewMetaFile.txt");

        //Get Material's meta file path
        var metaFilePath = AssetDatabase.GetTextMetaFilePathFromAssetPath("Assets/Material.mat");

        //Release CachedFileHandles to avoid any I/O errors
        AssetDatabase.ReleaseCachedFileHandles();

        //Replace the meta file with the contents of NewMetaFile.txt
        File.WriteAllText(metaFilePath, metaContent);
        AssetDatabase.Refresh();
    }
}
```

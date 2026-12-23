---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.ImportPackage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.ImportPackage.html"
source_sha256: fbb5a19e01efa8b085c896692a7bffaced21749c2028efad601fc0f4c23dd9ee
---

# [AssetDatabase](AssetDatabase.md).ImportPackage

## Declaration

```csharp
public static void ImportPackage(string packagePath,
bool interactive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| packagePath | The path to the package. |
| interactive | Set to true to open an import dialog box on import. Set to false to import all assets in the package into the project. |

### Description

Imports the package at `packagePath` into the current project.

```csharp
using UnityEditor;
using UnityEngine;

public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Import Package Example")]
    static void ImportPackageExample()
    {
        var texturePackageNames = new[] {"groundTextures2k.unitypackage", "groundTextures4k.unitypackage"};
        foreach (var package in texturePackageNames)
        {
            AssetDatabase.ImportPackage(package, false);
        }
    }
}
```

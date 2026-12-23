---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpeedTreeImporter.SearchAndRemapMaterials.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpeedTreeImporter.SearchAndRemapMaterials.html"
source_sha256: 42bebdd14052fb14ae5b0113711442f2a4e4e67cfe36597a6d7454fe62da251f
---

# [SpeedTreeImporter](SpeedTreeImporter.md).SearchAndRemapMaterials

[Switch to Manual](../Manual/class-SpeedTreeImporter.md "Go to SpeedTreeImporter Component in the Manual")

## Declaration

```csharp
public bool SearchAndRemapMaterials(string materialFolderPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| materialFolderPath | The path to search for matching materials. |

### Returns

**bool**
Returns true if any materials have been remapped, otherwise false.

### Description

Search the project for matching materials and use them instead of the internal materials.

Unity follows specific naming conventions when importing SpeedTree materials. This allows Unity to search for matching material assets by name.  
  
The **materialFolderPath** is relative to the project folder, for example "Assets/MyModel Materials".  
  
Throws **ArgumentNullException** when the path is *null* and **ArgumentException** when the file path is *empty*.

```csharp
using UnityEditor;

public class MaterialRemapper : AssetPostprocessor
{
    void OnPreprocessModel()
    {
        var importer = assetImporter as SpeedTreeImporter;
        importer.SearchAndRemapMaterials(importer.materialFolderPath);
    }
}
```

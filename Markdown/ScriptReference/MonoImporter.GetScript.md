---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.GetScript.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.GetScript.html"
source_sha256: 3b891f6dae6f0ce7cbf222cf1edd2ee328ead79515c55effa5f187f17c775af3
---

# [MonoImporter](MonoImporter.md).GetScript

## Declaration

```csharp
public MonoScript GetScript();
```

### Returns

**MonoScript**
Returns the imported script.

### Description

Gets the imported [MonoScript](MonoScript.md). If the imported C# file contains multiple classes, the first is returned.

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Output the Name of an Imported MonoScript")]
    public static void OutputTheNameOfAnImportedMonoScript()
    {
        var assetPath = "Assets/MyMonoBehaviour.cs";
        var monoImporter = AssetImporter.GetAtPath(assetPath) as MonoImporter;

        var monoScript = monoImporter.GetScript();
        Debug.Log($"{assetPath} contains {monoScript.GetClass().FullName}");
    }
}
```

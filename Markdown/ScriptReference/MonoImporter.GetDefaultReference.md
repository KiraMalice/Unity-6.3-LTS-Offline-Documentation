---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.GetDefaultReference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.GetDefaultReference.html"
source_sha256: d5c8c2e06d3e20d425535f54ab54c1ce42682c17644a8583a34e52cd1ce9b547
---

# [MonoImporter](MonoImporter.md).GetDefaultReference

## Declaration

```csharp
public Object GetDefaultReference(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of a public field in the imported [MonoScript](MonoScript.md). |

### Returns

**Object**
The Unity object to use as a default value for the given reference field.

### Description

Gets the default value for a reference field in the imported [MonoScript](MonoScript.md).

Additional resources: [MonoImporter.SetDefaultReferences](MonoImporter.SetDefaultReferences.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Get Default Reference")]
    public static void GetDefaultReference()
    {
        var assetPath = "Assets/MyMonoBehaviour.cs";
        var monoImporter = AssetImporter.GetAtPath(assetPath) as MonoImporter;
        var value = monoImporter.GetDefaultReference("MyGameObject");
        Debug.Log($"Default reference for MyGameObject in {monoImporter.GetScript().GetClass().FullName} is {value}");
    }
}
```

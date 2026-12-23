---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.SetDefaultReferences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.SetDefaultReferences.html"
source_sha256: ed761a7782886980bed7a5c743b8606ffe9d8d5f0cae3555f7895c2326fe650c
---

# [MonoImporter](MonoImporter.md).SetDefaultReferences

## Declaration

```csharp
public void SetDefaultReferences(string[] name,
Object[] target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | An array of names of public fields in the imported [MonoScript](MonoScript.md). The type of each field must be derived from UnityEngine.Object. |
| target | An array of objects to use as default values. The size of the array must match the size of the names array. The array can include null values. |

### Description

Sets default references for this [MonoScript](MonoScript.md).

When the Unity Editor instantiates this [MonoScript](MonoScript.md), it uses the default values to populate the named fields.
Additional resources: [MonoImporter.GetDefaultReference](MonoImporter.GetDefaultReference.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Set Default References")]
    public static void SetDefaultReferences()
    {
        var assetPath = "Assets/MyMonoBehaviour.cs";
        var monoImporter = AssetImporter.GetAtPath(assetPath) as MonoImporter;

        var gameObject = AssetDatabase.LoadAssetAtPath<GameObject>(AssetDatabase.GUIDToAssetPath(AssetDatabase.FindAssets("Cube")[0]));
        var material = AssetDatabase.LoadAssetAtPath<Material>(AssetDatabase.GUIDToAssetPath(AssetDatabase.FindAssets("defaultMat")[0]));

        var names = new string[] {"MyGameObject", "MyMaterial"};
        var values = new Object[] {gameObject, material};
        monoImporter.SetDefaultReferences(names, values);
        monoImporter.SaveAndReimport();
    }
}
```

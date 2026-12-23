---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.RemoveObjectFromAsset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.RemoveObjectFromAsset.html"
source_sha256: 40bdf0cbb2235b4945cc7c564c267c88ef9c328ca3157a6e3c44ab22192105d2
---

# [AssetDatabase](AssetDatabase.md).RemoveObjectFromAsset

## Declaration

```csharp
public static void RemoveObjectFromAsset(Object objectToRemove);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectToRemove | Object to remove. |

### Description

Removes object from its asset (Additional resources: [AssetDatabase.AddObjectToAsset](AssetDatabase.AddObjectToAsset.md)).

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;

public class Scriptable : ScriptableObject
{
}
public class AssetDatabaseExamples : MonoBehaviour
{
    [MenuItem("AssetDatabase/Remove Object From Asset Example")]
    public static void RemoveObjectFromAssetExample()
    {
        var scriptableObjectList = new List<Scriptable>();

        //Create Scriptable Objects and store them in a List
        for (var i = 0; i < 10; i++)
        {
            scriptableObjectList.Add(ScriptableObject.CreateInstance<Scriptable>());
            AssetDatabase.CreateAsset(scriptableObjectList[i], $"Assets/ScriptableObjects/SO{i}.asset");
        }

        //Add Materials as Sub Assets to the Scriptable Objects
        foreach (var so in scriptableObjectList)
        {
            AssetDatabase.AddObjectToAsset(new Material(Shader.Find("Standard")), so);
        }
        AssetDatabase.SaveAssets();

        //Remove Materials from their Scriptable Objects
        foreach (var so in scriptableObjectList)
        {
            var material =
                AssetDatabase.LoadAssetAtPath(AssetDatabase.GetAssetPath(so), typeof(Material));
            AssetDatabase.RemoveObjectFromAsset(material);
        }
        AssetDatabase.SaveAssets();
    }
}
```

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.Load.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.Load.html"
source_sha256: 839c5854ff2d945934a5067790326da2ae28285c21d70da488a73ac21f10e112
---

# [EditorGUIUtility](EditorGUIUtility.md).Load

## Declaration

```csharp
public static Object Load(string path);
```

### Description

Load a built-in resource.

This function will look in Assets/Editor Default Resources/ + path for the resource.
If not there, it will try the built-in editor resources by name.

```csharp
using UnityEngine;
using UnityEditor;

public class LoadExample
{
    [MenuItem("Examples/Load Editor Texture Example")]
    static void loadExample()
    {
        Texture tex  = (Texture)EditorGUIUtility.Load("aboutwindow.mainheader");
        Debug.Log("Got: " + tex.name + " !");

        Renderer r = GameObject.Find("Cube").GetComponent<Renderer>();
        r.sharedMaterial.mainTexture = tex;
    }
}
```

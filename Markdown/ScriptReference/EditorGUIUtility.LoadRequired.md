---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.LoadRequired.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.LoadRequired.html"
source_sha256: 6c3b31fbfda3ddb96173a1ad55f2bb526ccf6eea84094841bd2a44f98fa07172
---

# [EditorGUIUtility](EditorGUIUtility.md).LoadRequired

## Declaration

```csharp
public static Object LoadRequired(string path);
```

### Description

Load a required built-in resource.

This function will look in Assets/Editor Default Resources/ folder
for the required resource. The example below shows an the loading of an iPhone
texture and used to texture a cube.

```csharp
using UnityEngine;
using UnityEditor;

public class LoadRequiredExample
{
    [MenuItem("Examples/LoadRequired Editor Example")]
    static void loadRequiredExample()
    {
        Texture tex  = (Texture)EditorGUIUtility.LoadRequired("BuildSettings.iPhone");

        Renderer r = GameObject.Find("Cube").GetComponent<Renderer>();
        r.sharedMaterial.mainTexture = tex;
    }
}
```

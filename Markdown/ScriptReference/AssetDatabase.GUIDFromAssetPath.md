---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.GUIDFromAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.GUIDFromAssetPath.html"
source_sha256: aab82b0a50f26b75ad225a1fd2ab291ff3776f35e0cae5e8e08038efd770f6b9
---

# [AssetDatabase](AssetDatabase.md).GUIDFromAssetPath

## Declaration

```csharp
public static GUID GUIDFromAssetPath(string path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Project relative path for the asset. |

### Returns

**GUID**
The GUID of the asset. An all-zero GUID denotes an invalid asset path.

### Description

Get the GUID for the asset at `path`.

All paths are relative to the project folder, for example: "Assets/MyTextures/hello.png".

```csharp
using UnityEngine;
using UnityEditor;

public static class Example
{
    [MenuItem("AssetDatabase/GUIDFromAssetPath")]
    static void Doit()
    {
        GUID t = AssetDatabase.GUIDFromAssetPath("Assets/texture.jpg");
        Debug.Log(t.ToString());
    }
}
```

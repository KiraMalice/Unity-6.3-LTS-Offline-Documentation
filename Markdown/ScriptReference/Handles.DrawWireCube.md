---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawWireCube.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawWireCube.html"
source_sha256: 4240947ab2eafa555332746f82a472ca9bd1fb526b4b73a15e812cb91be68a34
---

# [Handles](Handles.md).DrawWireCube

## Declaration

```csharp
public static void DrawWireCube(Vector3 center,
Vector3 size);
```

### Description

Draw a wireframe box with `center` and `size`.

```csharp
using UnityEditor;
using UnityEngine;
using System.Collections;

//this class should exist somewhere in your project
public class WireCubeExample : MonoBehaviour
{
    public Vector3 size;

    // ...other code...
}
```

```csharp
// Editor script. This would go into an Editor directory.
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(WireCubeExample))]
public class WireBoxExample : Editor
{
    void OnSceneGUI()
    {
        Handles.color = Color.yellow;
        WireCubeExample myObj = (WireCubeExample)target;
        Handles.DrawWireCube(myObj.transform.position, myObj.size);
    }
}
```

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.EndHorizontal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.EndHorizontal.html"
source_sha256: d217f850d9b17f725df45b29a9183d8e7609a7feb39a9b2f5ad509a42db17edf
---

# [GUILayout](GUILayout.md).EndHorizontal

## Declaration

```csharp
public static void EndHorizontal();
```

### Description

Close a group started with BeginHorizontal.

![](../../StaticFiles/ScriptRefImages/GUILayoutHorizontal.png)
  
*Horizontal Layout.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.BeginHorizontal("box");

        GUILayout.Button("I'm the first button");
        GUILayout.Button("I'm to the right");

        // End the horizontal group we began above
        GUILayout.EndHorizontal();
    }
}
```

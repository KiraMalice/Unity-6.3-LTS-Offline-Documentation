---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.EndVertical.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.EndVertical.html"
source_sha256: c203b9d8db447ab64604789012c4826aea5ad7a76e0702ad99e394740a383443
---

# [GUILayout](GUILayout.md).EndVertical

## Declaration

```csharp
public static void EndVertical();
```

### Description

Close a group started with BeginVertical.

![](../../StaticFiles/ScriptRefImages/GUILayoutVertical.png)
  
*Vertical Layout.*

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.BeginVertical("box");

        GUILayout.Button("I'm the top button");
        GUILayout.Button("I'm the bottom button");

        // End the vertical group we started above
        GUILayout.EndVertical();
    }
}
```

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUILayout.ExpandWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUILayout.ExpandWidth.html"
source_sha256: 3d22ccff8c91cdee40efd9e13e2d13928a509fa0a1825f10b129bdc46a26ab3c
---

# [GUILayout](GUILayout.md).ExpandWidth

## Declaration

```csharp
public static GUILayoutOption ExpandWidth(bool expand);
```

### Description

Option passed to a control to allow or disallow horizontal expansion.

If this is true, the enclosed UI elements can expand to fill the available horizontal width.  
  
![](../../StaticFiles/ScriptRefImages/ExpandWidth.png).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void OnGUI()
    {
        GUILayout.BeginVertical();
        GUILayout.Button("Short Button", GUILayout.ExpandWidth(false));
        GUILayout.Button("Very very long Button");
        GUILayout.EndVertical();
    }
}
```

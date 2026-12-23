---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIContent-none.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIContent-none.html"
source_sha256: 493070fa3a363a80a6eb3e013c1330ec6e5e036af0ea87ff6453acc7ebc77968
---

# [GUIContent](GUIContent.md).none

## Declaration

```csharp
public static GUIContent none;
```

### Description

Shorthand for empty content.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUI.Button(new Rect(0, 0, 100, 20), GUIContent.none);
    }
}
```

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIContent-text.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIContent-text.html"
source_sha256: 1ff3d3df3814a19d0323c0d85db2fdfae5fa17a5e681e9167eb8ec3f2e6b9775
---

# [GUIContent](GUIContent.md).text

## Declaration

```csharp
public string text;
```

### Description

The text contained.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void OnGUI()
    {
        GUI.Button(new Rect(0, 0, 100, 20), new GUIContent("Click me!"));
    }
}
```

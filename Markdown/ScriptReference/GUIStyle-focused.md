---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-focused.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-focused.html"
source_sha256: b8dbe41f8d0cd5de6f8cee4796f24f1b35db17ac348312581962e0173e9b5790
---

# [GUIStyle](GUIStyle.md).focused

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState focused;
```

### Description

Rendering settings for when the element has keyboard focus.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUI.skin.button.focused.textColor = Color.blue;
    }
}
```

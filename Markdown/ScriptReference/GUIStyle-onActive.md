---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-onActive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-onActive.html"
source_sha256: 9b26465a17671dc81bc4d593334a9c59d6d44f5d299345a204ab41daf47a89c4
---

# [GUIStyle](GUIStyle.md).onActive

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState onActive;
```

### Description

Rendering settings for when the element is turned on and pressed down.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Sets the text color of button to yellow when an
    // element is turned on and pressed down.
    void OnGUI()
    {
        GUI.skin.button.onActive.textColor = Color.yellow;
    }
}
```

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-onFocused.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-onFocused.html"
source_sha256: 4834c3e6befab773fd05b094f5faa99bb8fab35f16cd4d95ee935f30089382b3
---

# [GUIStyle](GUIStyle.md).onFocused

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState onFocused;
```

### Description

Rendering settings for when the element has keyboard and is turned on.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUI.skin.button.onFocused.textColor = Color.green;
    }
}
```

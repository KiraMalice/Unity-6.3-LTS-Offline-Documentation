---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-settings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-settings.html"
source_sha256: 7c69029e421d516323f53ea85d07c2dc1ca2c2a7d110bd402aca88d1e5074260
---

# [GUISkin](GUISkin.md).settings

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUISettings settings;
```

### Description

Generic settings for how controls should behave with this skin.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Sets the selection color to cyan

    string str = "This is a string with\ntwo lines of text";

    void OnGUI()
    {
        GUI.skin.settings.selectionColor = Color.cyan;
        str = GUILayout.TextArea(str);
    }
}
```

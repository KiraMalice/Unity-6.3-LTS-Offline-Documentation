---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font.GetOSInstalledFontNames.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font.GetOSInstalledFontNames.html"
source_sha256: 2e51e7221e571897759cc2232a143af17e5cba68d1c4c33ac15b267f9688a7b5
---

# [Font](Font.md).GetOSInstalledFontNames

## Declaration

```csharp
public static string[] GetOSInstalledFontNames();
```

### Returns

**string[]**
An array of the names of all fonts installed on the machine.

### Description

Get names of fonts installed on the machine.

GetOSInstalledFontNames lets you get the names of all the fonts installed on the machine. These names can be passed to [CreateDynamicFontFromOSFont](Font.CreateDynamicFontFromOSFont.md), to dynamically render text using any font installed on the user's OS.

```csharp
using UnityEngine;
using System.Collections;

// A simple UI to display a selection of OS fonts and allow changing the UI font to any of them.
public class FontSelector : MonoBehaviour
{
    Vector2 scrollPos;
    string[] fonts;

    void Start()
    {
        fonts = Font.GetOSInstalledFontNames();
    }

    void OnGUI()
    {
        scrollPos = GUILayout.BeginScrollView(scrollPos);

        foreach (var font in fonts)
        {
            if (GUILayout.Button(font))
                GUI.skin.font = Font.CreateDynamicFontFromOSFont(font, 12);
        }
        GUILayout.EndScrollView();
    }
}
```

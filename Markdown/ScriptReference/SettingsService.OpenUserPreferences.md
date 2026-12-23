---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsService.OpenUserPreferences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsService.OpenUserPreferences.html"
source_sha256: ee0fa66eaddb808198700411fcac15aff7a78b6a30c7df34f5767e94e51f5eb6
---

# [SettingsService](SettingsService.md).OpenUserPreferences

## Declaration

```csharp
public static EditorWindow OpenUserPreferences(string settingsPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settingsPath | Settings path of the item to select (for example, 'Preferences/Keys' or 'Preferences/2D'). |

### Returns

**EditorWindow**
Returns an instance to the Settings window.

### Description

Open the Preferences window with the specified settings item already selected.

```csharp
using UnityEditor;
using UnityEngine;

class MyCustomWindow : EditorWindow
{
    void OnGUI()
    {
        if (GUILayout.Button("Open my custom preference"))
        {
            SettingsService.OpenUserPreferences("Preferences/MyCustomPref");
        }

        if (GUILayout.Button("Open my custom project settings"))
        {
            SettingsService.OpenProjectSettings("Project/MyCustomSettings");
        }
    }
}
```

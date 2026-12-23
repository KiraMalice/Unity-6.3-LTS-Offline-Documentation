---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsService.OpenProjectSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsService.OpenProjectSettings.html"
source_sha256: 2c8ec90bbefe47d1834f0c78372264d2e55e8bdff4c65d305897ed2ba2f10fa5
---

# [SettingsService](SettingsService.md).OpenProjectSettings

## Declaration

```csharp
public static EditorWindow OpenProjectSettings(string settingsPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settingsPath | Settings paths of the item to select (for example, 'Project/Player' or 'Project/Quality'). |

### Returns

**EditorWindow**
Returns an instance to the Settings window.

### Description

Open the Project Settings window with the specified settings item already selected.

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

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SettingsProvider.OnTitleBarGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SettingsProvider.OnTitleBarGUI.html"
source_sha256: e2d1aaf222a8c9cef819d8ab38fc9b34b22394878d0b0b01e9837f26c8bbd43d
---

# [SettingsProvider](SettingsProvider.md).OnTitleBarGUI

## Declaration

```csharp
public void OnTitleBarGUI();
```

### Description

Use this function to override drawing the title for the SettingsProvider using IMGUI. This allows you to add custom UI (such as a toolbar button) next to the title. [AssetSettingsProvider](AssetSettingsProvider.md) uses this mecanism to display the "add to preset" and the "help" buttons.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;
using EditorStyles = UnityEditor.EditorStyles;

class SimpleIMGUISettingsProvider : SettingsProvider
{
    SerializedObject m_Settings;
    const string k_MyCustomSettingsPath = "Assets/Editor/MyCustomSettings.asset";
    public SimpleIMGUISettingsProvider(string path, SettingsScope scope = SettingsScope.User)
        : base(path, scope) {}

    public override void OnGUI(string searchContext)
    {
        // Use IMGUI to display UI:
        EditorGUILayout.PropertyField(m_Settings.FindProperty("m_Number"), new GUIContent("My Number"));
        EditorGUILayout.PropertyField(m_Settings.FindProperty("m_SomeString"), new GUIContent("Some string"));
        m_Settings.ApplyModifiedPropertiesWithoutUndo();
    }

    public override void OnTitleBarGUI()
    {
        // This button appears right after the Title of the currently selected SettingsProvider:
        if (GUILayout.Button("Help!", EditorStyles.miniButton))
        {
            Debug.Log("You are on your own.");
        }
    }
}
```

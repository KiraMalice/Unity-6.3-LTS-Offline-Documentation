---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.ISettingsInspectorExtension.OnInspectorGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.ISettingsInspectorExtension.OnInspectorGUI.html"
source_sha256: d58a05848f5dbbc5ac0f3b80a40db20be6648702912a825a0aa6edc354a6266d
---

# [ISettingsInspectorExtension](VersionControl.ISettingsInspectorExtension.md).OnInspectorGUI

## Declaration

```csharp
public void OnInspectorGUI();
```

### Description

Allows you to add custom GUI controls to the version control settings in the inspector.

```csharp
using UnityEditor;
using UnityEditor.VersionControl;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject, ISettingsInspectorExtension
{
    public void OnInspectorGUI()
    {
        var oldUsername = EditorUserSettings.GetConfigValue("vcCustomUsername");
        var newUsername = EditorGUILayout.TextField("Username:", oldUsername);
        if (newUsername != oldUsername)
            EditorUserSettings.SetConfigValue("vcCustomUsername", newUsername);
    }
}
```

Additional resources: [ISettingsInspectorExtension](VersionControl.ISettingsInspectorExtension.md), [VersionControlObject](VersionControl.VersionControlObject.md).

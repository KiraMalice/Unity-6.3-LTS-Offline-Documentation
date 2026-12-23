---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.IInspectorWindowExtension.InvalidateVersionControlBarState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.IInspectorWindowExtension.InvalidateVersionControlBarState.html"
source_sha256: 85e93a143569a34117e86a630dec8f93d42fb3862ba8a29c663f8b59e5f3e8b2
---

# [IInspectorWindowExtension](VersionControl.IInspectorWindowExtension.md).InvalidateVersionControlBarState

## Declaration

```csharp
public void InvalidateVersionControlBarState();
```

### Description

Resets any cached state for the version control bar.

This method can be left empty if there's no cached state.

```csharp
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject, IInspectorWindowExtension
{
    string m_State;

    public void OnVersionControlBar(Editor editor)
    {
        if (m_State == null)
            m_State = "Ready";
        GUILayout.Label("State: " + m_State);
    }

    public void InvalidateVersionControlBarState()
    {
        m_State = null;
    }
}
```

Additional resources: [IInspectorWindowExtension](VersionControl.IInspectorWindowExtension.md), [VersionControlObject](VersionControl.VersionControlObject.md).

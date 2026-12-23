---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.IInspectorWindowExtension.OnVersionControlBar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.IInspectorWindowExtension.OnVersionControlBar.html"
source_sha256: 314930fe8dbba8039a7be6cd67b06f8a23b8f5e61d1798cd3a1b3420728dcb46
---

# [IInspectorWindowExtension](VersionControl.IInspectorWindowExtension.md).OnVersionControlBar

## Declaration

```csharp
public void OnVersionControlBar(Editor editor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editor | Inspector that contains the version control bar. |

### Description

Allows you to add custom GUI controls to the version control bar in the specified inspector.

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

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle.DrawHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle.DrawHandle.html"
source_sha256: 5c3d38a39d359c10bdb8a04100847f22549fd44d091a7fe254fa908b42a90023
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).DrawHandle

## Declaration

```csharp
public void DrawHandle();
```

### Description

A function to display this instance in the current handle camera using its current configuration.

Always write properties to the handle before calling this function. Place the calls to this function inside [EditorGUI.BeginChangeCheck](EditorGUI.BeginChangeCheck.md) and [EditorGUI.EndChangeCheck](EditorGUI.EndChangeCheck.md) to detect user interaction and read the updated properties from the handle.  
  
Additional resources: [Editor.OnSceneGUI](Editor.OnSceneGUI.md), [Handles.SetCamera](Handles.SetCamera.md).

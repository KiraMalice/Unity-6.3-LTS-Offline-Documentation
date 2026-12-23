---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle.DrawHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle.DrawHandle.html"
source_sha256: d2e252a0ed261be974a9c1d368afa0ca5f90df9274407b4d531540ed94636974
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).DrawHandle

## Declaration

```csharp
public void DrawHandle();
```

### Description

A function to display this instance in the current handle camera using its current configuration.

Always write properties to the handle before calling this function. Place the calls to this function inside [EditorGUI.BeginChangeCheck](EditorGUI.BeginChangeCheck.md) and [EditorGUI.EndChangeCheck](EditorGUI.EndChangeCheck.md) to detect user interaction and read the updated properties from the handle.  
  
Additional resources: [Editor.OnSceneGUI](Editor.OnSceneGUI.md), [Handles.SetCamera](Handles.SetCamera.md).

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor-target.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor-target.html"
source_sha256: f70512b80dd783238941136a4b3984a86ed10cb24b2980a8f26f56eb04fb96e7
---

# [Editor](Editor.md).target

## Declaration

```csharp
public Object target;
```

### Description

The object being inspected.

For editors that support multi-object editing, the target property should not be used inside [OnInspectorGUI](Editor.OnInspectorGUI.md) since it only refers to the first of the edited objects.
It should still be used in [OnSceneGUI](Editor.OnSceneGUI.md) and [OnPreviewGUI](Editor.OnPreviewGUI.md), which will be called once for each of the selected objects with the target property referring to each of them in turn.  
  
Additional resources: [targets](Editor-targets.md), [serializedObject](Editor-serializedObject.md), [Editor](Editor.md) class.

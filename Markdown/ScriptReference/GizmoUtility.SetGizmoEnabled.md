---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GizmoUtility.SetGizmoEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GizmoUtility.SetGizmoEnabled.html"
source_sha256: 5a0980c2658f11d7104a49f37d2f865e5880154fa7347a61175401617e41d2da
---

# [GizmoUtility](GizmoUtility.md).SetGizmoEnabled

## Declaration

```csharp
public static void SetGizmoEnabled(Type type,
bool enabled,
bool addToRecentlyChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The component type to render or hide gizmos. |
| enabled | Set true to render gizmos in the Scene View, false to hide. |
| addToRecentlyChanged | Set true to append this component to the "Recently Changed" list in the Annotation Window. |

### Description

Enable or disable gizmo rendering in the Scene View for a component type. Gizmos are the simple lines and guides drawn by component editors. For example, the Camera frustum guidelines are gizmos.

Type must be assignable to UnityEngine.Component.

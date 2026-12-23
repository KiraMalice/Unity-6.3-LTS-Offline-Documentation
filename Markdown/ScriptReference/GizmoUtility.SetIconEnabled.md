---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GizmoUtility.SetIconEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GizmoUtility.SetIconEnabled.html"
source_sha256: b0862c27e4f2e160789213d035db719b97b25bec12789b3ba842dd226153f530
---

# [GizmoUtility](GizmoUtility.md).SetIconEnabled

## Declaration

```csharp
public static void SetIconEnabled(Type type,
bool enabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The component type to render or hide icons. |
| enabled | Set true to render icons for this component type in the Scene View, false to hide. |

### Description

Enable or disable icon rendering for all objects in the Scene View for a component type.

Type must be assignable to [Component](Component.md).

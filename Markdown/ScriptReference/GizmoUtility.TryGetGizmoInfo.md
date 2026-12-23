---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GizmoUtility.TryGetGizmoInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GizmoUtility.TryGetGizmoInfo.html"
source_sha256: bfe4120ee1b35113fc0f043d86d1ab3c40ead0ca5497447ead5427586f5cb4f1
---

# [GizmoUtility](GizmoUtility.md).TryGetGizmoInfo

## Declaration

```csharp
public static bool TryGetGizmoInfo(Type type,
out GizmoInfo info);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type to get GizmoInfo for. |
| info | The output argument will contain a valid GizmoInfo when this function returns true. |

### Returns

**bool**
Returns true if Unity has a gizmo or icon registered for the requested type.

### Description

Get a GizmoInfo for a type if it exists.

Type must be assignable to [Component](Component.md).

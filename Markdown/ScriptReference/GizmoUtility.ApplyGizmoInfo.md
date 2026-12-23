---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GizmoUtility.ApplyGizmoInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GizmoUtility.ApplyGizmoInfo.html"
source_sha256: 1de4708aa9a8cc65b8c5a2790a73469b5269acc13ff47a23d868e96ddaa91f5c
---

# [GizmoUtility](GizmoUtility.md).ApplyGizmoInfo

## Declaration

```csharp
public static void ApplyGizmoInfo(GizmoInfo info,
bool addToRecentlyChanged);
```

### Parameters

| Parameter | Description |
| --- | --- |
| info | The GizmoInfo to apply. |
| addToRecentlyChanged | Set true to append this component to the "Recently Changed" list in the Annotation Window. |

### Description

Apply [GizmoInfo.gizmoEnabled](GizmoInfo-gizmoEnabled.md) and [GizmoInfo.iconEnabled](GizmoInfo-iconEnabled.md) for a [GizmoInfo](GizmoInfo.md) object.

This is equivalent to calling [SetGizmoEnabled](GizmoUtility.SetGizmoEnabled.md) and [SetIconEnabled](GizmoUtility.SetIconEnabled.md).

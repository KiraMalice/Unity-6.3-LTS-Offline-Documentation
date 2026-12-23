---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GizmoType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GizmoType.html"
source_sha256: 1b6f1de9017418e220578d586cd3bf9efbac7d6d6af598285f9b6cc31f13ac8e
---

# GizmoType

enumeration

## Declaration

```csharp

```

### Description

Determines how a gizmo is drawn or picked in the Unity editor.

The types can be combined together with an OR operator.  
  
Additional resources: [DrawGizmo](DrawGizmo.md).

### Properties

| Property | Description |
| --- | --- |
| [Pickable](GizmoType.Pickable.md) | The gizmo can be picked in the editor. |
| [NotInSelectionHierarchy](GizmoType.NotInSelectionHierarchy.md) | Draw the gizmo if it is not selected and also no parent/ancestor is selected. |
| [NonSelected](GizmoType.NonSelected.md) | Draw the gizmo if it is not selected. |
| [Selected](GizmoType.Selected.md) | Draw the gizmo if it is selected. |
| [Active](GizmoType.Active.md) | Draw the gizmo if it is active (shown in the inspector). |
| [InSelectionHierarchy](GizmoType.InSelectionHierarchy.md) | Draw the gizmo if it is selected or it is a child/descendent of the selected. |

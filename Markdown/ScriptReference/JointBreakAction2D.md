---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointBreakAction2D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointBreakAction2D.html"
source_sha256: 1d7b0b94a7f8728d781e5d9d0e02456cb672cada7e91ec07672ce2c8d81d8942
---

# JointBreakAction2D

enumeration

## Declaration

```csharp

```

### Description

Options for selecting which action to take when a [Joint2D](Joint2D.md) breaks.

Additional resources: [Joint2D.breakAction](Joint2D-breakAction.md), [Joint2D.breakForce](Joint2D-breakForce.md) or [Joint2D.breakTorque](Joint2D-breakTorque.md).

### Properties

| Property | Description |
| --- | --- |
| [Ignore](JointBreakAction2D.Ignore.md) | When the Joint2D breaks, no action will be taken and Joint2D.OnJointBreak2D will not be called. |
| [CallbackOnly](JointBreakAction2D.CallbackOnly.md) | When the Joint2D breaks, call Joint2D.OnJointBreak2D but take no other action. |
| [Disable](JointBreakAction2D.Disable.md) | When the Joint2D breaks, call Joint2D.OnJointBreak2D and then disable the component. |
| [Destroy](JointBreakAction2D.Destroy.md) | When the Joint2D breaks, call Joint2D.OnJointBreak2D and then destroy the component. |

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Accessibility.AccessibilityState.Selected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Accessibility.AccessibilityState.Selected.html"
source_sha256: 75693913bf8990e4bb45ce31a9834130abbb8617de148eebd2def7325bb7802e
---

# [AccessibilityState](Accessibility.AccessibilityState.md).Selected

## Declaration

```csharp

```

### Description

The visual element represented by the accessibility node is currently selected, such as a selected table row
or a selected button in a segmented control.

**Platform-specific behavior**
  
  
For nodes with a role other than [AccessibilityRole.Toggle](Accessibility.AccessibilityRole.Toggle.md):

- **Android**: If this role is set on a node, the screen reader announces the node as "selected".
- **iOS**: If this role is set on a node, the screen reader announces the node as "selected".
- **macOS**: If this role is set on a node, the screen reader announces the node as "selected".
- **Windows**: If this role is set on a node, the screen reader announces the node as "on".

For nodes with the role [AccessibilityRole.Toggle](Accessibility.AccessibilityRole.Toggle.md), see that role's documentation.
  
  
**Notes**

- On macOS, this state is only supported for nodes with the role [AccessibilityRole.Button](Accessibility.AccessibilityRole.Button.md), [AccessibilityRole.Toggle](Accessibility.AccessibilityRole.Toggle.md) or [AccessibilityRole.Dropdown](Accessibility.AccessibilityRole.Dropdown.md).
- On Windows, this state is only supported for nodes with the role [AccessibilityRole.Button](Accessibility.AccessibilityRole.Button.md) or [AccessibilityRole.Toggle](Accessibility.AccessibilityRole.Toggle.md)

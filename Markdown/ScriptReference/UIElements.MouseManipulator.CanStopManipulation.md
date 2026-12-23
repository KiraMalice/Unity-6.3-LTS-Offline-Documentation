---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseManipulator.CanStopManipulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseManipulator.CanStopManipulation.html"
source_sha256: 195524e64c4a972cb2a77476e7db631284e4c708bf2c9bd2758e6a10cedc5938
---

# [MouseManipulator](UIElements.MouseManipulator.md).CanStopManipulation

## Declaration

```csharp
protected bool CanStopManipulation(UIElements.IMouseEvent e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | MouseEvent to validate. |

### Returns

**bool**
True if MouseEvent uses the current activator button. False otherwise.

### Description

Checks whether the MouseEvent is related to this Manipulator.

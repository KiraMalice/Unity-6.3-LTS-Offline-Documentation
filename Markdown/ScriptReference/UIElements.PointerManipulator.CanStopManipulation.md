---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerManipulator.CanStopManipulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerManipulator.CanStopManipulation.html"
source_sha256: 9432e320a92d7b72cfe67e87ae34901ed5539a335c57eef923cb6bf7bf82dfe2
---

# [PointerManipulator](UIElements.PointerManipulator.md).CanStopManipulation

## Declaration

```csharp
protected bool CanStopManipulation(UIElements.IPointerEvent e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | PointerEvent to validate. |

### Returns

**bool**
True if PointerEvent uses the current activator button. False otherwise.

### Description

Checks whether the PointerEvent is related to this Manipulator.

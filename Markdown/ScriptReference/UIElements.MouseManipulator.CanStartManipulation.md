---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MouseManipulator.CanStartManipulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MouseManipulator.CanStartManipulation.html"
source_sha256: 7902de89816633b484cc2814b79a3a1e05f5e494d2991cfb53f057950229b0fe
---

# [MouseManipulator](UIElements.MouseManipulator.md).CanStartManipulation

## Declaration

```csharp
protected bool CanStartManipulation(UIElements.IMouseEvent e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | The MouseEvent to validate. |

### Returns

**bool**
True if the event satisfies the requirements. False otherwise.

### Description

Checks whether MouseEvent satisfies all of the ManipulatorActivationFilter requirements.

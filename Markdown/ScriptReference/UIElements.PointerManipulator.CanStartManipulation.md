---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PointerManipulator.CanStartManipulation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PointerManipulator.CanStartManipulation.html"
source_sha256: 9155715fdb55532674ca608898b309a9f09a456c85764f5d508cb6b8402df4c3
---

# [PointerManipulator](UIElements.PointerManipulator.md).CanStartManipulation

## Declaration

```csharp
protected bool CanStartManipulation(UIElements.IPointerEvent e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| e | The PointerEvent to validate. |

### Returns

**bool**
True if the event satisfies the requirements. False otherwise.

### Description

Checks whether PointerEvent satisfies all of the ManipulatorActivationFilter requirements.

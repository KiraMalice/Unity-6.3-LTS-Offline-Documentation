---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.SetEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.SetEnabled.html"
source_sha256: b30ee12b2c62b1b509fe0221927a21c81605c076b0c18222cf55e19826aa0ea1
---

# [VisualElement](UIElements.VisualElement.md).SetEnabled

## Declaration

```csharp
public void SetEnabled(bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | New enabled state |

### Description

Changes the [VisualElement](UIElements.VisualElement.md) enabled state. A disabled visual element does not receive most events.

The method disables the local flag of the VisualElement and implicitly disables its children.
It does not affect the local enabled flag of each child.
  
  
A disabled visual element does not receive most input events, such as mouse and keyboard events. However, it can still respond to Attach or Detach events, and geometry change events.
  
  
When an element is disabled, its style changes to visually indicate it's inactive.
  
  
Additional resources: [VisualElement.enabledSelf](UIElements.VisualElement-enabledSelf.md)

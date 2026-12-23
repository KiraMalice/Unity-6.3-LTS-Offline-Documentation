---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.ClearBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.ClearBinding.html"
source_sha256: ad3d845e60a5cad7fffe4c9bf549398467d82192c3d6ea7aa218d37a13fd1744
---

# [VisualElement](UIElements.VisualElement.md).ClearBinding

## Declaration

```csharp
public void ClearBinding(UIElements.BindingId bindingId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingId | The id of the binding to unbind on this element. |

### Description

Removes a binding from the element.

This is equivalent to calling SetBinding with a `null` value./>

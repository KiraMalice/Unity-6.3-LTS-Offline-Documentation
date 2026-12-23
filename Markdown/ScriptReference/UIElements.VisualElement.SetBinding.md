---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.SetBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.SetBinding.html"
source_sha256: 8c64676f28f686bed8809badbfb02ff68b1721c7cc0ddceba36797dafbcb6a45
---

# [VisualElement](UIElements.VisualElement.md).SetBinding

## Declaration

```csharp
public void SetBinding(UIElements.BindingId bindingId,
UIElements.Binding binding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingId | The binding ID. |
| binding | The binding object. |

### Description

Assigns a binding between a target and a source.

Passing a value of `null` for binding removes the binding.

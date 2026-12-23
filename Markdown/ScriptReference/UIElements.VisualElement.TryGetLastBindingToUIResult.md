---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.TryGetLastBindingToUIResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.TryGetLastBindingToUIResult.html"
source_sha256: 806d4f8684885b5a69f280492078b1da4e171b0f60ac637e4f421f13df116b33
---

# [VisualElement](UIElements.VisualElement.md).TryGetLastBindingToUIResult

## Declaration

```csharp
public bool TryGetLastBindingToUIResult(ref UIElements.BindingId bindingId,
out UIElements.BindingResult result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingId | The ID of the binding object. |
| result | The result of the last binding operation to the UI. |

### Returns

**bool**
`true` if the binding object has been updated; `false` otherwise.

### Description

Returns the last [BindingResult](UIElements.BindingResult.md) of a binding object from the data source to the UI.

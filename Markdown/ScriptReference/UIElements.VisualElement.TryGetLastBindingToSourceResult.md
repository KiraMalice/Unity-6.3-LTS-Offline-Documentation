---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.TryGetLastBindingToSourceResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.TryGetLastBindingToSourceResult.html"
source_sha256: c3663a302780b9396948757bd9f6247e7c9e3df68cd79c1488f4684c92beede5
---

# [VisualElement](UIElements.VisualElement.md).TryGetLastBindingToSourceResult

## Declaration

```csharp
public bool TryGetLastBindingToSourceResult(ref UIElements.BindingId bindingId,
out UIElements.BindingResult result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingId | The ID of the binding object. |
| result | The result of the last binding operation to the data source. |

### Returns

**bool**
`true` if the binding object has been updated; `false` otherwise.

### Description

Returns the last [BindingResult](UIElements.BindingResult.md) of a binding object from the UI to the data source.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.TryGetBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.TryGetBinding.html"
source_sha256: 647ce559b48d7c66e27eb95a7db2118d56edd44e9e2bcdd6ae58e42f05823516
---

# [VisualElement](UIElements.VisualElement.md).TryGetBinding

## Declaration

```csharp
public bool TryGetBinding(UIElements.BindingId bindingId,
out UIElements.Binding binding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingId | The binding ID. |
| binding | When this method returns, contains the binding associated with the target property, if it exists; otherwise contains `null` |

### Returns

**bool**
`true` if the binding exists; `false` otherwise.

### Description

Gets the binding instance for the provided targeted property.

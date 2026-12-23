---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.VisualElement.TryGetDataSourceContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.VisualElement.TryGetDataSourceContext.html"
source_sha256: 9a280e309c6039edcd4c2aa1ee349ab36f03348a4291b056256c9992ecc25797
---

# [VisualElement](UIElements.VisualElement.md).TryGetDataSourceContext

## Declaration

```csharp
public bool TryGetDataSourceContext(UIElements.BindingId bindingId,
out UIElements.DataSourceContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bindingId | The binding ID to query. |
| context | The resulting context object. |

### Returns

**bool**
Returns `true` if a binding with the provided id was registered on the element; `false` otherwise.

### Description

Queries the dataSource and dataSourcePath of a binding object.

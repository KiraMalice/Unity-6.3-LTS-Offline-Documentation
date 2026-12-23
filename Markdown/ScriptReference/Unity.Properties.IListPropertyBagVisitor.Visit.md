---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IListPropertyBagVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IListPropertyBagVisitor.Visit.html"
source_sha256: f72c9d78ab2ea7894dc16195120c70c98eefee223298bab21fe215b6a92a0fe2
---

# [IListPropertyBagVisitor](Unity.Properties.IListPropertyBagVisitor.md).Visit

## Declaration

```csharp
public void Visit(IListPropertyBag<TList,TElement> properties,
ref TList container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | The properties of the container. |
| container | The container being visited. |

### Description

Implement this method to accept visitation for a collection of properties.

This method is invoked by IListPropertyBagAccept\_1.Accept.

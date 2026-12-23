---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ICollectionPropertyBagVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ICollectionPropertyBagVisitor.Visit.html"
source_sha256: a35b6299446cc005c7951a4f53b215c27f696a008beae1386e95c4f9c88331fb
---

# [ICollectionPropertyBagVisitor](Unity.Properties.ICollectionPropertyBagVisitor.md).Visit

## Declaration

```csharp
public void Visit(ICollectionPropertyBag<TCollection,TElement> properties,
ref TCollection container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | The properties of the container. |
| container | The container being visited. |

### Description

Implement this method to accept visitation for a collection of properties.

This method is invoked by ICollectionPropertyBagAccept\_1.Accept.

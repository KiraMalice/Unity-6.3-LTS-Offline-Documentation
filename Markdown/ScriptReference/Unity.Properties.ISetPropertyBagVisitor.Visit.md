---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ISetPropertyBagVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ISetPropertyBagVisitor.Visit.html"
source_sha256: b8950b09cc42415050925acac3b1926efc1439f1dad5dfb9c3426b5c2d438564
---

# [ISetPropertyBagVisitor](Unity.Properties.ISetPropertyBagVisitor.md).Visit

## Declaration

```csharp
public void Visit(ISetPropertyBag<TSet,TValue> properties,
ref TSet container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | The properties of the container. |
| container | The container being visited. |

### Description

Implement this method to accept visitation for a collection of properties.

This method is invoked by ISetPropertyBagAccept\_1.Accept.

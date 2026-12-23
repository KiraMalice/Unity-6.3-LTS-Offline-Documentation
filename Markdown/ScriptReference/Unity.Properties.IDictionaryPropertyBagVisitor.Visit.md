---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IDictionaryPropertyBagVisitor.Visit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IDictionaryPropertyBagVisitor.Visit.html"
source_sha256: e1fab69b9135dc8c365a40efd0947666233152ea81f5aad6623c8310ed5cc8d1
---

# [IDictionaryPropertyBagVisitor](Unity.Properties.IDictionaryPropertyBagVisitor.md).Visit

## Declaration

```csharp
public void Visit(IDictionaryPropertyBag<TDictionary,TKey,TValue> properties,
ref TDictionary container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | The properties of the container. |
| container | The container being visited. |

### Description

Implement this method to accept visitation for a collection of properties.

This method is invoked by IDictionaryPropertyBagAccept\_1.

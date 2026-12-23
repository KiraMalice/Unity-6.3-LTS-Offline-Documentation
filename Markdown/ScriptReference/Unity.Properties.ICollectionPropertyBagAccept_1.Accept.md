---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ICollectionPropertyBagAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ICollectionPropertyBagAccept_1.Accept.html"
source_sha256: 63b7a251a9365c83a0b6cdda51aed5d4ca5408245339640458e6f565b7399f17
---

# [ICollectionPropertyBagAccept<T0>](Unity.Properties.ICollectionPropertyBagAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.ICollectionPropertyBagVisitor visitor,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| container | The container being visited. |

### Description

Call this method to invoke ICollectionPropertyBagVisitor.Visit\_2 with the strongly typed container.

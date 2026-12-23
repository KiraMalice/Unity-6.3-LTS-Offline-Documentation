---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IListPropertyBagAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IListPropertyBagAccept_1.Accept.html"
source_sha256: 510041d94084bc67edc94e736503199bf03f503819ad640158b06d6ab3a14c3b
---

# [IListPropertyBagAccept<T0>](Unity.Properties.IListPropertyBagAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.IListPropertyBagVisitor visitor,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| container | The container being visited. |

### Description

Call this method to invoke IListPropertyBagVisitor.Visit\_2 with the strongly typed container.

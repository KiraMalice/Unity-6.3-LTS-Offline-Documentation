---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ISetPropertyBagAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ISetPropertyBagAccept_1.Accept.html"
source_sha256: d6c71bda88785ad8d8339a7a1f55cf67f35eb386976c26068b14fe9d3de8694b
---

# [ISetPropertyBagAccept<T0>](Unity.Properties.ISetPropertyBagAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.ISetPropertyBagVisitor visitor,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| container | The container being visited. |

### Description

Call this method to invoke ISetPropertyBagVisitor.Visit\_2 with the strongly typed container.

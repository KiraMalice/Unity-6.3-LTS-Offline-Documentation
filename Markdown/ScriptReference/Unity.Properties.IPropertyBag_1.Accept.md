---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IPropertyBag_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IPropertyBag_1.Accept.html"
source_sha256: c30b96a5e4e4db0ab4682dda1aa9912d3a8e9738e59ddce9176f7e138ec546d0
---

# [IPropertyBag<T0>](Unity.Properties.IPropertyBag_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.IPropertyBagVisitor visitor,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| container | The container being visited. |

### Description

Call this method to invoke IPropertyBagVisitor.Visit\_1 with the strongly typed container.

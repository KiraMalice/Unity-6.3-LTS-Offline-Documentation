---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IPropertyAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IPropertyAccept_1.Accept.html"
source_sha256: e6c34c419e319c66dfcaa0e55578d22f10ccfb4a36fbb47b1ecd68a73e614ae3
---

# [IPropertyAccept<T0>](Unity.Properties.IPropertyAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.IPropertyVisitor visitor,
ref TContainer container);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| container | The container being visited. |

### Description

Call this method to invoke IPropertyVisitor.Visit\_2 with the strongly typed container and value.

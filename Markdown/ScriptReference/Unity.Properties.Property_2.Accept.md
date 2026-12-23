---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.Property_2.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.Property_2.Accept.html"
source_sha256: 480c9fb87227a87d1ee66a83107249a25d5addfc6103b9856a29361cf55c3ee1
---

# [Property<T0,T1>](Unity.Properties.Property_2.md).Accept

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

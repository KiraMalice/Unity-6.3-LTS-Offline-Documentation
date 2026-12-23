---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ISetPropertyAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ISetPropertyAccept_1.Accept.html"
source_sha256: d73534df91953d3bf7bdf27301d3d1c778fd269bcf10c349deadd4f8b4b50612
---

# [ISetPropertyAccept<T0>](Unity.Properties.ISetPropertyAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.ISetPropertyVisitor visitor,
Property<TContainer,TSet> property,
ref TContainer container,
ref TSet set);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| property | The property being visited. |
| container | The container being visited. |
| set | The set value. |

### Description

Call this method to invoke ISetPropertyVisitor.Visit{TContainer, TSet, TValue}.

This method is used to join the container, the key and the value type.

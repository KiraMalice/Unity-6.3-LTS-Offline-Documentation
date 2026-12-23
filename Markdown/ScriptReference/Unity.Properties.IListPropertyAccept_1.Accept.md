---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.IListPropertyAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.IListPropertyAccept_1.Accept.html"
source_sha256: 3043b036678a871c884d6be8429af58fcf3f3322aa21fdf0230a131689fedf89
---

# [IListPropertyAccept<T0>](Unity.Properties.IListPropertyAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.IListPropertyVisitor visitor,
Property<TContainer,TList> property,
ref TContainer container,
ref TList list);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| property | The property being visited. |
| container | The container being visited. |
| list | The list value. |

### Description

Call this method to invoke IListPropertyVisitor.Visit{TContainer, TList, TElement}.

This method is used to join the container type and element type.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Properties.ICollectionPropertyAccept_1.Accept.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Properties.ICollectionPropertyAccept_1.Accept.html"
source_sha256: 0c682eba31f1262d6583b9203630fe2960959c48fa6e14e36f6a525cb630e716
---

# [ICollectionPropertyAccept<T0>](Unity.Properties.ICollectionPropertyAccept_1.md).Accept

## Declaration

```csharp
public void Accept(Unity.Properties.ICollectionPropertyVisitor visitor,
Property<TContainer,TCollection> property,
ref TContainer container,
ref TCollection collection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| visitor | The visitor being run. |
| property | The property being visited. |
| container | The container being visited. |
| collection | The collection value |

### Description

Call this method to invoke ICollectionPropertyVisitor.Visit{TContainer, TCollection, TElement}.

This method is used to join the container type and element type.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UQueryBuilder_1.Class.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UQueryBuilder_1.Class.html"
source_sha256: f7d63f3c9dfb48583954b7067583e198a5b6ed6b69947d85b4717b2187d4599e
---

# [UQueryBuilder<T0>](UIElements.UQueryBuilder_1.md).Class

## Declaration

```csharp
public UQueryBuilder<T> Class(string classname);
```

### Parameters

| Parameter | Description |
| --- | --- |
| classname | The class to use in the query. |

### Description

Selects all elements with the specified class in the class list, as specified with the `class` attribute in a UXML file or added with [VisualElement.AddToClassList](UIElements.VisualElement.AddToClassList.md) method.

This method can be called multiple times in order to select elements with multiple classes.
To select elements by their C# type, use OfType\_1.

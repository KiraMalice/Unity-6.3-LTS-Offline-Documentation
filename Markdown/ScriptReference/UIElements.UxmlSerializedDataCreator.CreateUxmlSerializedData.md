---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlSerializedDataCreator.CreateUxmlSerializedData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlSerializedDataCreator.CreateUxmlSerializedData.html"
source_sha256: 945ed3a5e14c9ff60d986c28f409d533ed47e9477dcbb5d715a86d6ea96b0f91
---

# [UxmlSerializedDataCreator](UIElements.UxmlSerializedDataCreator.md).CreateUxmlSerializedData

## Declaration

```csharp
public static UIElements.VisualElement.UxmlSerializedData CreateUxmlSerializedData(Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type that contains the [UxmlSerializedData](UIElements.VisualElement.UxmlSerializedData.md). The type must belong to a class that's actively decorated with either the [UxmlElementAttribute](UIElements.UxmlElementAttribute.md) or [UxmlObjectAttribute](UIElements.UxmlObjectAttribute.md) attribute. |

### Description

Creates a [UxmlSerializedData](UIElements.VisualElement.UxmlSerializedData.md) instance for the given type with default values applied.

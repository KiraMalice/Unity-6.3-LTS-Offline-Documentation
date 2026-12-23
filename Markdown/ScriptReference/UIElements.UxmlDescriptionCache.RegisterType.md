---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlDescriptionCache.RegisterType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlDescriptionCache.RegisterType.html"
source_sha256: e12ebdb2bb48da6950f05e61237ff483ba9a2ef772993c63d1fd82ccc23f86ba
---

# [UxmlDescriptionCache](UIElements.UxmlDescriptionCache.md).RegisterType

## Declaration

```csharp
public static void RegisterType(Type type,
UxmlAttributeNames[] attributeNames,
bool isEditorOnly);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type to register. |
| attributeNames | The pre-processed UXML attribute information. |
| isEditorOnly | Indicates whether the type is editor-only. |

### Description

Registers pre-processed UXML attribute descriptions.

This is used by the code generator when a control is using [UxmlElementAttribute](UIElements.UxmlElementAttribute.md) and
[UxmlAttributeAttribute](UIElements.UxmlAttributeAttribute.md).

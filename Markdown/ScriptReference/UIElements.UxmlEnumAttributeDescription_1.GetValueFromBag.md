---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlEnumAttributeDescription_1.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlEnumAttributeDescription_1.GetValueFromBag.html"
source_sha256: c42359dfaeeb94a5d58c7bc845eba8bc06ae07b2f8fdb7a899eb2b5d86689524
---

# [UxmlEnumAttributeDescription<T0>](UIElements.UxmlEnumAttributeDescription_1.md).GetValueFromBag

## Declaration

```csharp
public T GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**T**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.

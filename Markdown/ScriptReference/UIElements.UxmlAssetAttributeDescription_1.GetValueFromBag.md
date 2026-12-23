---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlAssetAttributeDescription_1.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlAssetAttributeDescription_1.GetValueFromBag.html"
source_sha256: 435fb2a4e1bc0949d292609314a30f1baab0c5cfd2c2401c1c6ef7414fd324d6
---

# [UxmlAssetAttributeDescription<T0>](UIElements.UxmlAssetAttributeDescription_1.md).GetValueFromBag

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

Retrieves the value of this attribute from the attribute bag. Returns it if it is found, otherwise return null.

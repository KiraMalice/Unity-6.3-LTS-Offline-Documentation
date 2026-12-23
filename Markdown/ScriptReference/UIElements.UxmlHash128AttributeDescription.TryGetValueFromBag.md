---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlHash128AttributeDescription.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlHash128AttributeDescription.TryGetValueFromBag.html"
source_sha256: 25a049d0752487a96b14518a5e7b844ecb70098c0da549910fa3a4e91e83cbb3
---

# [UxmlHash128AttributeDescription](UIElements.UxmlHash128AttributeDescription.md).TryGetValueFromBag

## Declaration

```csharp
public bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
ref Hash128 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |
| value | The value of the attribute. |

### Returns

**bool**
True if the value is found, false otherwise.

### Description

Attempts to retrieve the value of this attribute from the attribute bag and returns true if found, otherwise false.

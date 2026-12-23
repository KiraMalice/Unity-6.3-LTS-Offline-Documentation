---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IUxmlAttributes.TryGetAttributeValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IUxmlAttributes.TryGetAttributeValue.html"
source_sha256: cfbe68b0da31d4e0e6411c5f2c75ad5320473614050aea5ccb51619fe721cbcb
---

# [IUxmlAttributes](UIElements.IUxmlAttributes.md).TryGetAttributeValue

## Declaration

```csharp
public bool TryGetAttributeValue(string attributeName,
out string value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attributeName | Attribute name. |
| value | The attribute value or null if not found. |

### Returns

**bool**
True if the attribute was found, false otherwise.

### Description

Get the value of an attribute as a string.

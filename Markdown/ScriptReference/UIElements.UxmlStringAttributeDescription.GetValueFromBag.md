---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlStringAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlStringAttributeDescription.GetValueFromBag.html"
source_sha256: 07d2a227a6e31ae8b11383040e9228c1b3e04bb52cf2c1ad1755a84d6fbbca71
---

# [UxmlStringAttributeDescription](UIElements.UxmlStringAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
public string GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes. |
| cc | The context in which the values are retrieved. |

### Returns

**string**
The value of the attribute.

### Description

Retrieves the value of this attribute from the attribute bag. Returns the value if found; otherwise, it returns defaultValue.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlAttributeDescription.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlAttributeDescription.GetValueFromBag.html"
source_sha256: 58ef3e56b3259a884f0fe28a5db1cd528c314da931a67cfc957883312d62398d
---

# [UxmlAttributeDescription](UIElements.UxmlAttributeDescription.md).GetValueFromBag

## Declaration

```csharp
protected T GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
Func<string,T,T> converterFunc,
T defaultValue);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | A bag containing attributes and their values as strings. |
| cc | The context in which the values are retrieved. |
| converterFunc | A function to convert a string value to type T. |
| defaultValue | The value to return if the attribute is not found in the bag. |

### Returns

**T**
The attribute value from the bag, or defaultValue if the attribute is not found.

### Description

Get the attribute value from the attribute bag.

The attribute is looked up using name. If it is not found, each obsoleteNames is tried in turn, from first to last.

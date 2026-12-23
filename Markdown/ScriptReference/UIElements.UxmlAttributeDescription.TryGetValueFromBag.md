---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlAttributeDescription.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlAttributeDescription.TryGetValueFromBag.html"
source_sha256: bdf6065c406645e5becbe2a55accdafbebeffcbfaa2cc276a5160e3e0ba090fa
---

# [UxmlAttributeDescription](UIElements.UxmlAttributeDescription.md).TryGetValueFromBag

## Declaration

```csharp
protected bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
Func<string,T,T> converterFunc,
T defaultValue,
ref T value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | A bag contains attributes and their values as strings. |
| cc | The context in which the values are retrieved. |
| converterFunc | A function to convert a string value to type T. |
| defaultValue | The value to return if the attribute is not found in the bag. |
| value | If the attribute could be retrieved, the retrieved value converted by the conversion function or the default value if the retrieved value could not de converted. |

### Returns

**bool**
True if the value is found, false otherwise.

### Description

Tries to get the attribute value from the attribute bag.

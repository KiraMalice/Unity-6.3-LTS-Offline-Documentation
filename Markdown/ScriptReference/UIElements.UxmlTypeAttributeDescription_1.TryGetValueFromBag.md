---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlTypeAttributeDescription_1.TryGetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlTypeAttributeDescription_1.TryGetValueFromBag.html"
source_sha256: f37c8d4f411269219294e6f5e1db29de3bdf7768dbd21351e5979bdab0024201
---

# [UxmlTypeAttributeDescription<T0>](UIElements.UxmlTypeAttributeDescription_1.md).TryGetValueFromBag

## Declaration

```csharp
public bool TryGetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc,
ref Type value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The attribute bag. |
| cc | The context in which the method retrieves attribute values. |
| value | The attribute's value. |

### Returns

**bool**
True if the method can retrieve the attribute's value. False otherwise.

### Description

Method that tries to retrieve an attribute's value from an attribute bag.. Returns true if it is found, otherwise returns false.

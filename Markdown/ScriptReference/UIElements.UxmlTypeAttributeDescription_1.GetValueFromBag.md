---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlTypeAttributeDescription_1.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlTypeAttributeDescription_1.GetValueFromBag.html"
source_sha256: 962e967a43a0817563db5080628136e9cc5ba25fdeb09914568d915d80b4e1e5
---

# [UxmlTypeAttributeDescription<T0>](UIElements.UxmlTypeAttributeDescription_1.md).GetValueFromBag

## Declaration

```csharp
public Type GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The attribute bag. |
| cc | The context in which the method retrieves attribute values. |

### Returns

**Type**
The attribute's value. If the method cannot find the value, returns defaultValue.

### Description

Method that retrieves an attribute's value from an attribute bag. Returns it if it is found, otherwise return defaultValue.

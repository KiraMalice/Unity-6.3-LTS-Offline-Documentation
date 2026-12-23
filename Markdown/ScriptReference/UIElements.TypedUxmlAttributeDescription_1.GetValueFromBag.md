---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TypedUxmlAttributeDescription_1.GetValueFromBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TypedUxmlAttributeDescription_1.GetValueFromBag.html"
source_sha256: e2882ed8e5436df2bff07d172f8be1eb9228c6d673d607740c3045dba171cbb4
---

# [TypedUxmlAttributeDescription<T0>](UIElements.TypedUxmlAttributeDescription_1.md).GetValueFromBag

## Declaration

```csharp
public T GetValueFromBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The bag of attributes where to get the actual value. |
| cc | The creation context. |

### Returns

**T**
The value of type T.

### Description

Use this method to obtain the actual value of the attribute.

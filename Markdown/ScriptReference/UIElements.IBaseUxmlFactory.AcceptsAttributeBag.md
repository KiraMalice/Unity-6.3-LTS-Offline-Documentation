---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IBaseUxmlFactory.AcceptsAttributeBag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IBaseUxmlFactory.AcceptsAttributeBag.html"
source_sha256: 443d624bfbb7f8074c0961befb6f032d2e1c8aef26c858cea55fb14a7ed63400
---

**Method group is Obsolete**

# [IBaseUxmlFactory](UIElements.IBaseUxmlFactory.md).AcceptsAttributeBag

## Declaration

```csharp
Obsolete 


public bool AcceptsAttributeBag(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | The attribute bag. |
| cc | The creation context. |

### Returns

**bool**
True if the factory accepts the content of the attribute bag. False otherwise.

### Description

Returns true if the factory accepts the content of the attribute bag.

Use this function to validate the content of the attribute bag against the requirements of your factory. If a required attribute is missing or if an attribute value is incorrect, return false. Otherwise, if the bag content is acceptable to your factory, return true.

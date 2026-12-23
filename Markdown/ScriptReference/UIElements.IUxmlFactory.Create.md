---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IUxmlFactory.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IUxmlFactory.Create.html"
source_sha256: f1b3c58925a1651a416147661f52336c3b2d9c1baebe5f3c3ab9adc814167523
---

**Method group is Obsolete**

# [IUxmlFactory](UIElements.IUxmlFactory.md).Create

## Declaration

```csharp
Obsolete 


public UIElements.VisualElement Create(UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bag | A bag of name-value pairs, one for each attribute of the UXML element. This can be used to initialize the properties of the created object. |
| cc | When the element is created as part of a template instance inserted in another document, this contains information about the insertion point. |

### Returns

**VisualElement**
The created object.

### Description

Instantiate and initialize an object of type `T0`.

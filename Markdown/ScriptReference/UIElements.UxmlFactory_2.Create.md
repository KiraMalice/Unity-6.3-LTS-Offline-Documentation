---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlFactory_2.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlFactory_2.Create.html"
source_sha256: c90356edd961977efb1a7be949f116947c268839ec203fce594f578816990f3b
---

**Method group is Obsolete**

# [UxmlFactory<T0,T1>](UIElements.UxmlFactory_2.md).Create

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
The created element.

### Description

Instantiate an object of type `T0` and initialize it by calling `T1` UxmlTraitsInit method.

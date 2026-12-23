---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlTraits.Init.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlTraits.Init.html"
source_sha256: ea7d7e0ed10c474acdfec08ca69ff27592017e7e389de6886ad6d7e78ee8b377
---

**Method group is Obsolete**

# [UxmlTraits](UIElements.UxmlTraits.md).Init

## Declaration

```csharp
Obsolete 


public void Init(UIElements.VisualElement ve,
UIElements.IUxmlAttributes bag,
UIElements.CreationContext cc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| ve | The VisualElement to initialize. |
| bag | A bag of name-value pairs, one for each attribute of the UXML element. |
| cc | When the element is created as part of a template instance inserted in another document, this contains information about the insertion point. |

### Description

Initialize a [VisualElement](UIElements.VisualElement.md) instance with values from the UXML element attributes.

Override this function in your traits class to initialize your C# object with values read from the UXML document.

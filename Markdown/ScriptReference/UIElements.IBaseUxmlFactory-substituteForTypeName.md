---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IBaseUxmlFactory-substituteForTypeName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IBaseUxmlFactory-substituteForTypeName.html"
source_sha256: d72b68ba023a1d22a50023ec0371549d88547e5a4d92d6b065e0a3b592cdaecd
---

**Method group is Obsolete**

# [IBaseUxmlFactory](UIElements.IBaseUxmlFactory.md).substituteForTypeName

## Declaration

```csharp
Obsolete 

public string substituteForTypeName;
```

### Description

The type of element for which this element type can substitute for.

Enables the element to appear anywhere the substituteForTypeName element can appear in a UXML document.
For example, if an element restricts its children to Button elements (using the uxmlChildElementsDescription property), elements that have substitueForTypeName return `Button` are accepted as children of that element.  
  
 The value of this property is used for the element's substitutionGroup attribute in UXML schema definition.

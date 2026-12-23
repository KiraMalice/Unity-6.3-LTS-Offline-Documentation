---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlObjectReferenceAttribute-types.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlObjectReferenceAttribute-types.html"
source_sha256: a56099d0fd51669216b17285f520a95f263e91a17c8b5852c309975d9975ca8e
---

# [UxmlObjectReferenceAttribute](UIElements.UxmlObjectReferenceAttribute.md).types

## Declaration

```csharp
public Type[] types;
```

### Description

In UI Builder, when adding a UXML Object to a field that has multiple derived types,
a dropdown list appears with a selection of available types that can be added to the field. By default,
this list comprises all types that inherit from the UXML object type. You can use a parameter
to specify a list of accepted types to be displayed, rather than showing all available types

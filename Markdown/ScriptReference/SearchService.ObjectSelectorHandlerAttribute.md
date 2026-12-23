---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorHandlerAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorHandlerAttribute.html"
source_sha256: 582032d1fbbf4258d8c18f9d6f5aff1dc24e98e949d6269a9811eb4b0566e36c
---

**Removed**

# ObjectSelectorHandlerAttribute

class in
UnityEditor.SearchService

## Declaration

```csharp
Obsolete
```

### Description

A class attribute that allows you to define dynamic constraint on a MonoBehavior or [ScriptableObject](ScriptableObject.md)'s field for the object selector.

This attribute identifies methods as custom object selector handlers. Handlers require editor-specific objects to work. If you want to constrain a [UnityEngine](UnityEngine.md) script's field, you must define a custom attribute, decorate the field with it, and use this attribute in your editor code when you declare your custom handler.

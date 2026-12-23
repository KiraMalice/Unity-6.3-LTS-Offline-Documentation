---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorHandlerWithTagsAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorHandlerWithTagsAttribute-ctor.html"
source_sha256: 78f68b58807ae24cfecb8bedb2f799f7bbc62dbc8a6a57d2853f0ad7814c84ec
---

**Removed**

# ObjectSelectorHandlerWithTagsAttribute Constructor

## Declaration

```csharp
Obsolete 


public ObjectSelectorHandlerWithTagsAttribute(params string[] tags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tags | An array of strings that represents the different tags to use as constraints. |

### Description

Constructor used to declare the SearchService.ObjectSelectorHandlerWithTagsAttribute on a field.

The "tags" parameter represents the tags to use as constraints. If there is more than one tag, the object selector shows [GameObject](GameObject.md)s or [Component](Component.md)s tagged with any of them.

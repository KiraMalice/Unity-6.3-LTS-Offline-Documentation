---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.BaseElement.AddElementDependencies.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.BaseElement.AddElementDependencies.html"
source_sha256: 06a81ef5895b509ebc61b7dfb88290361cbf454a582ff7cdd20a40dbe39289c2
---

# [BaseElement](Unity.Android.Gradle.BaseElement.md).AddElementDependencies

## Declaration

```csharp
public void AddElementDependencies(IEnumerable<uint> elements);
```

### Parameters

| Parameter | Description |
| --- | --- |
| elements | Collection of elements this element will depend on. |

### Description

Adds a list of dependencies by ID to this element.

This element depends on the given elements and therefore will be printed below the specified elements in the generated file.  
  
Unity throws an exception if:

- Any of the provided elements do not share the same parent.
- Any of the provided elements are empty.
- This element is empty.

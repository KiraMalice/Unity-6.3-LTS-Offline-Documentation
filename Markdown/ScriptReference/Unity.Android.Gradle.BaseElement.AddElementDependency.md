---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.BaseElement.AddElementDependency.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.BaseElement.AddElementDependency.html"
source_sha256: be259067f37727541ab8f5a15e4c098aaada3acdada4a129c02cad82de6e23e0
---

# [BaseElement](Unity.Android.Gradle.BaseElement.md).AddElementDependency

## Declaration

```csharp
public void AddElementDependency(Unity.Android.Gradle.BaseElement element);
```

## Declaration

```csharp
public void AddElementDependency(uint elementId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | Element which this element depend on. |
| elementId | ID of an element which this element will depend on. |

### Description

Adds a dependency to this element.

This element will depend on the given element and therefore will be printed below the specified element in the generated file. You can't set an empty element as a dependency of another element and you can't set any element as a dependency of an empty element.  
  
Unity throws an exception if:

- The provided element does not share the same parent.
- The provided element is empty.
- This element is empty.

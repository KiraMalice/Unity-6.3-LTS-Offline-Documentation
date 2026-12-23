---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.BaseBlock.AddElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.BaseBlock.AddElement.html"
source_sha256: 6d01eddefaef8ce74f744ddcd4ae5a801bc3bec0002773cc454e03dcefbde546
---

# [BaseBlock](Unity.Android.Gradle.BaseBlock.md).AddElement

## Declaration

```csharp
public void AddElement(Unity.Android.Gradle.BaseElement element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| element | Element to add as a child. |

### Description

Adds a new element as a child.

Unity throws an exception if:

- The provided element already has a parent.
- A parent of this element has a raw value set.
- This element has a raw value set.

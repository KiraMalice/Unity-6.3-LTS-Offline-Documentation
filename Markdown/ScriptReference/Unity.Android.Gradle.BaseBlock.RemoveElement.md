---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Android.Gradle.BaseBlock.RemoveElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Android.Gradle.BaseBlock.RemoveElement.html"
source_sha256: 21775a1b99942e72a5facd6dc1effb2b5e4c0e4a7e954ba3e459bc42c8f790d6
---

# [BaseBlock](Unity.Android.Gradle.BaseBlock.md).RemoveElement

## Declaration

```csharp
public Unity.Android.Gradle.BaseElement RemoveElement(uint id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Element ID. |

### Returns

**BaseElement**
The removed child element.

### Description

Removes a child element by id.

Removes a custom elements from the `Elements` list. If the element was a default element, it will be cleared and it will not appear in the file.

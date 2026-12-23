---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TagHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TagHandle.html"
source_sha256: 159389ce6dcc9eb61677af79d06e84ab57b6916dd3320f7d534fc09c8cac4f58
---

# TagHandle

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A handle to one of the tag values that can be applied to a GameObject.

If you are checking the tag on a GameObject to see if it matches a particular value, then using a TagHandle instead of the raw tag name can be faster.  
  
Additional resources: [GameObject.CompareTag](GameObject.CompareTag.md).

### Static Methods

| Method | Description |
| --- | --- |
| [GetExistingTag](TagHandle.GetExistingTag.md) | Get a handle to a existing defined tag. |

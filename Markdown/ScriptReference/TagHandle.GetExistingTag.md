---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TagHandle.GetExistingTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TagHandle.GetExistingTag.html"
source_sha256: 80b15899b07f45a990092cfb0f5d269c19b83d3cdca709b42d6069557988ab74
---

# [TagHandle](TagHandle.md).GetExistingTag

## Declaration

```csharp
public static TagHandle GetExistingTag(string tagName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tagName | The name of the tag to get a handle to. |

### Returns

**TagHandle**
A new TagHandle for the existing tag.

### Description

Get a handle to a existing defined tag.

This method can only be used to get references to tags that were already defined. If you pass a tag name which is not already defined, it will throw an exception.  
  
Additional resources: [GameObject.CompareTag](GameObject.CompareTag.md).

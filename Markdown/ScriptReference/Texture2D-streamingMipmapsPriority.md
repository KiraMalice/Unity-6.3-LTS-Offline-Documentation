---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D-streamingMipmapsPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D-streamingMipmapsPriority.html"
source_sha256: 6366ceffc71f9441e7fea08af7012325bc9b5da76c37570d4a7f43d4fc862913
---

# [Texture2D](Texture2D.md).streamingMipmapsPriority

## Declaration

```csharp
public int streamingMipmapsPriority;
```

### Description

Sets the relative priority for this Texture when reducing memory size to fit within the memory budget.

When mipmap streaming is enabled, Unity automatically reduces the size of Textures until they fit into the Texture streaming memory budget. This number is roughly a mipmap offset for the memory budget code. For example, with a priority of 2, Unity tries to use a mipmap two times larger than other Textures with a priority of 0. Negative values are also valid.

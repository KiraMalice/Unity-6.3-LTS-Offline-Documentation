---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap-streamingMipmapsPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap-streamingMipmapsPriority.html"
source_sha256: c677dddec8683a6648ded24ad736fcb81ef01ca7eaed571b5ef7aa57e242fc9e
---

# [Cubemap](Cubemap.md).streamingMipmapsPriority

## Declaration

```csharp
public int streamingMipmapsPriority;
```

### Description

Sets the relative priority for this Texture when reducing memory size to fit within the memory budget.

When mipmap streaming is enabled, Unity automatically reduces the size of Textures until they fit into the Texture streaming memory budget. This number is roughly a mipmap offset for the memory budget code. For example, with a priority of 2, Unity tries to use a mipmap two times larger than other Textures with a priority of 0. Negative values are also valid.

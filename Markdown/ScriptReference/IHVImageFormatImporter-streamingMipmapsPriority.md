---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IHVImageFormatImporter-streamingMipmapsPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IHVImageFormatImporter-streamingMipmapsPriority.html"
source_sha256: ae6d53b6153a4defab3d38d914ad0bb8b1c5cb15d991bbcbbcd61c8f983ad398
---

# [IHVImageFormatImporter](IHVImageFormatImporter.md).streamingMipmapsPriority

## Declaration

```csharp
public int streamingMipmapsPriority;
```

### Description

Relative priority for this texture when reducing memory size in order to hit the memory budget.

When mipmap streaming is enabled, Unity will automatically reduce the size of textures until they fit into the texture streaming memory limits. The priority value can be thought of as a mipmap offset for the memory budget code. For example, with a priority of 2, Unity will attempt to use a mipmap two times larger than textures with a priority of 0. Negative values are also valid.

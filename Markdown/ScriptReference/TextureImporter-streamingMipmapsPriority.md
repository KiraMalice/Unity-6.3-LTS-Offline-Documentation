---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-streamingMipmapsPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-streamingMipmapsPriority.html"
source_sha256: 15e722ad4e14016c312cf7da78a8a671eac1a1d7ce6dafda1cef114231f2e51a
---

# [TextureImporter](TextureImporter.md).streamingMipmapsPriority

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public int streamingMipmapsPriority;
```

### Description

Relative priority for this texture when reducing memory size in order to hit the memory budget.

When mipmap streaming is enabled, Unity will automatically reduce the size of textures until they fit into the texture streaming memory limits. The priority value can be thought of as a mipmap offset for the memory budget code. For example, with a priority of 2, Unity will attempt to use a mipmap two times larger than textures with a priority of 0.

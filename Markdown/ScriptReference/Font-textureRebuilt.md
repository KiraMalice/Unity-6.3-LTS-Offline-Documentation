---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Font-textureRebuilt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Font-textureRebuilt.html"
source_sha256: 914f44ea4eb1f8e176414b8a32c60db581d204ab182544f613c3913d28bf2209
---

# [Font](Font.md).textureRebuilt

## Declaration

```csharp

```

### Description

Set a function to be called when the dynamic font texture is rebuilt.

This lets you set a delegate function to be called when the dynamic font texture is rebuilt. This will happen when new characters added to the font no longer fit into the texture. The font texture will then be rebuilt to fit all needed characters. If you use custom meshes to render characters from the font, you will need to use this callback to regenerate such meshes, as previous UV coordinates from the Font will no longer be valid.
Additional resources: Example at [RequestCharactersInTexture](Font.RequestCharactersInTexture.md).

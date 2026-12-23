---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderPropertyFlags.NoScaleOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderPropertyFlags.NoScaleOffset.html"
source_sha256: c09721f3fabc4678a472e19dd5c583603b6062c4cd5a62ff6ba1f15d1f66434d
---

# [ShaderPropertyFlags](Rendering.ShaderPropertyFlags.md).NoScaleOffset

## Declaration

```csharp

```

### Description

Do not show UV scale/offset fields next to Textures in the default Material Inspector.

This flag is only relevant to Texture shader properties, and only hides the UI for UV scale/offset fields. Unity still serializes the underlying "*YourTexturePropertyName*\_ST" vector property in the Material Assets.  
  
This flag corresponds to the "[NoScaleOffset]" attribute.

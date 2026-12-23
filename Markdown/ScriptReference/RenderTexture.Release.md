---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.Release.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.Release.html"
source_sha256: d6dc397d97541244dba30ae09a12d0816b84db7cd381b4d3920fe8e64056d809
---

# [RenderTexture](RenderTexture.md).Release

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public void Release();
```

### Description

Releases the RenderTexture.

This function releases the hardware resources used by the render texture.
The texture itself is not destroyed, and will be automatically
created again when being used.  
  
As with other "native engine object" types, it is important to pay attention to the lifetime of any
render textures and release them when you are finished using them, as they will not be garbage
collected like normal managed types.  
  
Additional resources: [Create](RenderTexture.Create.md), [IsCreated](RenderTexture.IsCreated.md) functions.

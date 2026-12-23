---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-memorylessMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-memorylessMode.html"
source_sha256: 01929549a6969ec25f8a82aee233a2d091b0cc30dfbd4ece016dd8b4b47e4da7
---

# [RenderTexture](RenderTexture.md).memorylessMode

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public RenderTextureMemoryless memorylessMode;
```

### Description

The render texture memoryless mode property.

Use this property to set or return the render texture memoryless modes.  
  
Memoryless render textures are temporarily stored in the on-tile memory when it is rendered. It does not get stored in CPU or GPU memory. This reduces memory usage of your app but note that you cannot read or write to these render textures.  
  
On-tile memory is a high speed dedicated memory used by mobile GPUs when rendering.  
  
Memoryless render textures are supported when using the Metal graphics API on iOS 10+, tvOS 10+, and visionOS, or when using the Vulkan graphics API on Android-based platforms such as Meta Quest.  
  
Additional resources: [RenderTextureMemoryless](RenderTextureMemoryless.md).

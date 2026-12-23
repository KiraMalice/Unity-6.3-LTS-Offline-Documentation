---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.GetNativeDepthBufferPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.GetNativeDepthBufferPtr.html"
source_sha256: 387941c0be2526c1fa809c5304167f1d35eb410ed92cb79a298e9cc7f4c6e508
---

# [RenderTexture](RenderTexture.md).GetNativeDepthBufferPtr

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public IntPtr GetNativeDepthBufferPtr();
```

### Returns

**IntPtr**
Pointer to an underlying graphics API depth buffer resource.

### Description

Retrieve a native (underlying graphics API) pointer to the depth buffer resource.

Use this function to retrieve a pointer/handle corresponding to the depth buffer
part of the RenderTexture, as it is represented on the native graphics API level.
This can be used to enable depth buffer manipulation from [native code plugins](../Manual/native-plugin-interface.md).  
  
Use [Texture.GetNativeTexturePtr](Texture.GetNativeTexturePtr.md) to get a native pointer to the color buffer
of a render texture, and this function to get to the depth buffer part. For Depth and ShadowMap
render texture formats, the two functions return the same resource. The two functions will also return
the same resource if anti aliasing is enabled in the project's quality settings.  
  
Note that calling this function when using multi-threaded rendering will synchronize with the rendering
thread (a slow operation), so best practice is to set up needed texture pointers only at initialization
time.  
  
Additional resources: [Texture.GetNativeTexturePtr](Texture.GetNativeTexturePtr.md), [Native code plugins](../Manual/native-plugin-interface.md).

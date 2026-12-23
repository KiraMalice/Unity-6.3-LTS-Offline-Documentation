---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture.GetNativeTexturePtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture.GetNativeTexturePtr.html"
source_sha256: 4b264e5ab9b8595b64463990f873065d5f3ed2a18df148e3c9e65a53413b3ed7
---

# [Texture](Texture.md).GetNativeTexturePtr

## Declaration

```csharp
public IntPtr GetNativeTexturePtr();
```

### Returns

**IntPtr**
Pointer to an underlying graphics API Texture resource.

### Description

Retrieve a native (underlying graphics API) pointer to the Texture resource.

Use this function to retrieve a pointer/handle corresponding to a particular Texture
as it is represented on the native graphics API level.
This can be used to enable Texture manipulation from [native code plugins](../Manual/native-plugin-interface.md).  
  
Note: When you use the Unity APIs to modify the pixel data of a Texture object, it changes the underlying graphics API native pointer. Call GetNativeTexturePtr to get the new native pointer.  
  
For specific platforms, Unity has the following specifications:

- On Direct3D-like devices, Unity returns a pointer to the base Texture type (`ID3D11Resource` on D3D11, `ID3D12Resource` on D3D12).
- On OpenGL-like devices, the GL Texture "name" is returned; cast the pointer to an integer type to get it.
- On Metal, Unity returns an `id<MTLTexture>` pointer.
- On Vulkan, Unity returns an `VkImage` pointer.
- On platforms that do not support native code plug-ins, this function always returns NULL.

Note that calling this function when using multi-threaded rendering will synchronize with the rendering
thread (a slow operation), so best practice is to set up needed Texture pointers only at initialization
time.  
  
Additional resources: [Native code plugins](../Manual/native-plugin-interface.md), [Texture2D.CreateExternalTexture](Texture2D.CreateExternalTexture.md), [Cubemap.CreateExternalTexture](Cubemap.CreateExternalTexture.md), [RenderTexture.GetNativeDepthBufferPtr](RenderTexture.GetNativeDepthBufferPtr.md).

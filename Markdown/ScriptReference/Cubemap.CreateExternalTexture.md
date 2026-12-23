---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap.CreateExternalTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap.CreateExternalTexture.html"
source_sha256: 838cd8df4e1794fb0bcbea0519a9c7501c2433429d71248fe953cd0b81d9deb8
---

# [Cubemap](Cubemap.md).CreateExternalTexture

## Declaration

```csharp
public static Cubemap CreateExternalTexture(int width,
TextureFormat format,
bool mipmap,
IntPtr nativeTex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| size | The width and height of each face of the cubemap should be the same. |
| format | Format of underlying cubemap object. |
| mipmap | Does the cubemap have mipmaps? |
| nativeTex | Native cubemap texture object. |

### Description

Creates a Unity cubemap out of an externally created native cubemap object.

This function is mostly useful for [native code plugins](../Manual/native-plugin-interface.md) that create platform specific cubemap texture
objects outside of Unity, and need to use these cubemaps in Unity Scenes. It is also possible to create a cubemap in Unity and
get a pointer to the underlying platform representation; see [Texture.GetNativeTexturePtr](Texture.GetNativeTexturePtr.md).  
  
Parameters passed to CreateExternalTexture should match what the texture actually is; and the underlying texture should be a Cubemap (2D textures will not work).  
  
For **Direct3D**-like devices, the `nativeTex` parameter is a pointer to the underlying **Direct3D** base type, from which a texture can be created. They can be:  
• **D3D11**: `ID3D11ShaderResourceView*` or `ID3D11Texture2D*`  
• **D3D12**: `ID3D12Resource*`  
  
For **OpenGL**/**OpenGL ES**, the `nativeTex` parameter is a `GLuint`.  
  
For **Metal**, the `nativeTex` parameter is an `id<MTLTexture>`.  
  
For **Vulkan**, the `nativeTex` parameter is a `VkImage*`.  
  
Additional resources: [UpdateExternalTexture](Cubemap.UpdateExternalTexture.md), [Texture.GetNativeTexturePtr](Texture.GetNativeTexturePtr.md).

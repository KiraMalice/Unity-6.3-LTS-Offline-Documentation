---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap.UpdateExternalTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap.UpdateExternalTexture.html"
source_sha256: c276f49570f4fd7ac80b005e8018cab482e6f7025ad17be4b86b6f7cebbb1c89
---

# [Cubemap](Cubemap.md).UpdateExternalTexture

## Declaration

```csharp
public void UpdateExternalTexture(IntPtr nativeTexture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nativeTexture | Native cubemap texture object. |

### Description

Updates Unity cubemap to use different native cubemap texture object.

This method is mostly useful for [native code plugins](../Manual/native-plugin-interface.md) that create platform specific cubemap texture
objects outside of Unity, and need to use these cubemaps in Unity scenes. For a cubemap created with [CreateExternalTexture](Cubemap.CreateExternalTexture.md), this method switches to another underlying cubemap texture object if/when it changes.  
  
The actual contents of the native texture object will vary based on the native graphics API in use. For example, if DirectX is in use, the native texture object will need
to be a pointer to an ID3D11ShaderResourceView. If OpenGL/OpenGL ES is in use, the native texture object should be a GLuint. If Metal, then the native texture object should be a
MTLTexture.  
  
Additional resources: [CreateExternalTexture](Cubemap.CreateExternalTexture.md).

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderBuffer.GetNativeRenderBufferPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderBuffer.GetNativeRenderBufferPtr.html"
source_sha256: 2c6c4390281d377a20231114f268eb005125010e2d9c7566e5060402671a7eb2
---

# [RenderBuffer](RenderBuffer.md).GetNativeRenderBufferPtr

## Declaration

```csharp
public IntPtr GetNativeRenderBufferPtr();
```

### Returns

**IntPtr**
Opaque pointer that you can use in a low-level native plug-in interface.

### Description

Returns the native RenderBuffer: an opaque pointer to a Unity struct that you can use with Unity's low-level native plug-in interface.

The RenderBuffer.GetNativeRenderBufferPtr method retrieves the native pointer to a RenderBuffer. This pointer allows direct interaction with the underlying graphics API.
It provides low-level access to Unity's rendering system, enabling advanced integrations like external plugins.
Use this method when you need precise control over a RenderBuffer, for example, to set up external rendering systems or to implement custom native libraries.
Call GetNativeRenderBufferPtr() on a valid RenderBuffer instance, such as the color or depth target from a RenderTexture.  
  
Additional resources: [RenderBuffer](RenderBuffer.md),[native-plugin-interface](../Manual/native-plugin-interface.md).

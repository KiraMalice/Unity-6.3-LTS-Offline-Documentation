---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsDeviceType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsDeviceType.html"
source_sha256: 84e577ec23df023558ef534dac3db92c56cf30fff53e0f2c250eeb729c58ff48
---

# GraphicsDeviceType

enumeration

## Declaration

```csharp

```

### Description

Graphics device underlying backend API type.

The GraphicsDeviceType enumeration identifies the specific graphics API (like Direct3D, Vulkan, Metal, OpenGL) that Unity is currently using for rendering. Because Unity supports multiple APIs to run on diverse platforms and hardware, developers can query this type using SystemInfo.graphicsDeviceType. Knowing the active API (e.g., [GraphicsDeviceType.Direct3D11](Rendering.GraphicsDeviceType.Direct3D11.md), [GraphicsDeviceType.Vulkan](Rendering.GraphicsDeviceType.Vulkan.md), [GraphicsDeviceType.Metal](Rendering.GraphicsDeviceType.Metal.md)) enables developers to customize rendering logic, apply platform-specific optimizations, maintain compatibility across different hardware, or debug issues caused by API-specific behaviors or feature differences.  
  
Additional resources: [SystemInfo.graphicsDeviceType](SystemInfo-graphicsDeviceType.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class GraphicsDeviceTypeLog : MonoBehaviour
{
    void Start()
    {
        switch (SystemInfo.graphicsDeviceType)
        {
            case GraphicsDeviceType.Direct3D11:
                Debug.Log("Using DirectX 11.");
                break;
            case GraphicsDeviceType.Vulkan:
                Debug.Log("Using Vulkan.");
                break;
            default:
                Debug.Log("Using another graphics API.");
                break;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [Direct3D11](Rendering.GraphicsDeviceType.Direct3D11.md) | Direct3D 11 graphics API. |
| [Null](Rendering.GraphicsDeviceType.Null.md) | No graphics API. |
| [OpenGLES3](Rendering.GraphicsDeviceType.OpenGLES3.md) | OpenGL ES 3.0 graphics API. (deprecated on iOS and tvOS). |
| [XboxOne](Rendering.GraphicsDeviceType.XboxOne.md) | Xbox One graphics API using Direct3D 11. |
| [Metal](Rendering.GraphicsDeviceType.Metal.md) | iOS Metal graphics API. |
| [OpenGLCore](Rendering.GraphicsDeviceType.OpenGLCore.md) | OpenGL (Core profile - GL3 or later) graphics API. |
| [Direct3D12](Rendering.GraphicsDeviceType.Direct3D12.md) | Direct3D 12 graphics API. |
| [Vulkan](Rendering.GraphicsDeviceType.Vulkan.md) | Vulkan. |
| [XboxOneD3D12](Rendering.GraphicsDeviceType.XboxOneD3D12.md) | Xbox One graphics API using Direct3D 12. |
| [GameCoreXboxOne](Rendering.GraphicsDeviceType.GameCoreXboxOne.md) | Game Core Xbox One graphics API using Direct3D 12. |
| [GameCoreXboxSeries](Rendering.GraphicsDeviceType.GameCoreXboxSeries.md) | Game Core XboxSeries graphics API using Direct3D 12. |
| [WebGPU](Rendering.GraphicsDeviceType.WebGPU.md) | WebGPU (EXPERIMENTAL). |

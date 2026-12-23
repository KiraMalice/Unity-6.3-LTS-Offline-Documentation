---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RTClearFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RTClearFlags.html"
source_sha256: 3cce9e02517f7f4797f679114b2606f481452c3f28232be6564fe2fd39ced840
---

# RTClearFlags

enumeration

## Declaration

```csharp

```

### Description

Flags that determine which render targets Unity clears when you use [CommandBuffer.ClearRenderTarget](Rendering.CommandBuffer.ClearRenderTarget.md).

You can combine flags by using the bitwise OR operator.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

// Attach this script to a Camera and select a Clear Mode.
// When you enter Play mode, a command buffer clears the screen with different clear parameters.
[RequireComponent(typeof(Camera))]
public class MyClearScript : MonoBehaviour
{
    public enum ClearMode
    {
        All,
        ColorStencil
    }

    public ClearMode m_ClearMode;

    void Start()
    {
        var camera = GetComponent<Camera>();
        var buffer = new CommandBuffer();

        switch (m_ClearMode)
        {
            case ClearMode.All:
                // Clear color, depth and stencil render targets. Stencil is cleared with value 0xF0.
                buffer.ClearRenderTarget(RTClearFlags.All, Color.red, 1.0f, 0xF0);
                break;
            case ClearMode.ColorStencil:
                // Clear only color and stencil render targets. Stencil is cleared with value 0xF0.
                buffer.ClearRenderTarget((RTClearFlags)((int)RTClearFlags.Color | (int)RTClearFlags.Stencil), Color.green, 1.0f, 0xF0);
                break;
        }

        camera.AddCommandBuffer(CameraEvent.AfterSkybox, buffer);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.RTClearFlags.None.md) | Do not clear any render target. |
| [Color](Rendering.RTClearFlags.Color.md) | Clear all color render targets. |
| [Depth](Rendering.RTClearFlags.Depth.md) | Clear the depth buffer. |
| [Stencil](Rendering.RTClearFlags.Stencil.md) | Clear the stencil buffer. |
| [All](Rendering.RTClearFlags.All.md) | Clear all color render targets, the depth buffer, and the stencil buffer. This is equivalent to combining RTClearFlags.Color, RTClearFlags.Depth and RTClearFlags.Stencil. |
| [DepthStencil](Rendering.RTClearFlags.DepthStencil.md) | Clear both the depth and the stencil buffer. This is equivalent to combining RTClearFlags.Depth and RTClearFlags.Stencil. |
| [ColorDepth](Rendering.RTClearFlags.ColorDepth.md) | Clear both the color and the depth buffer. This is equivalent to combining RTClearFlags.Color and RTClearFlags.Depth. |
| [ColorStencil](Rendering.RTClearFlags.ColorStencil.md) | Clear both the color and the stencil buffer. This is equivalent to combining RTClearFlags.Color and RTClearFlags.Stencil. |
| [Color0](Rendering.RTClearFlags.Color0.md) | Clear color target 0. |
| [Color1](Rendering.RTClearFlags.Color1.md) | Clear color target 1. |
| [Color2](Rendering.RTClearFlags.Color2.md) | Clear color target 2. |
| [Color3](Rendering.RTClearFlags.Color3.md) | Clear color target 3. |
| [Color4](Rendering.RTClearFlags.Color4.md) | Clear color target 4. |
| [Color5](Rendering.RTClearFlags.Color5.md) | Clear color target 5. |
| [Color6](Rendering.RTClearFlags.Color6.md) | Clear color target 6. |
| [Color7](Rendering.RTClearFlags.Color7.md) | Clear color target 7. |

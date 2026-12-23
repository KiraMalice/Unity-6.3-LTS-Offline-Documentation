---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Display.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Display.html"
source_sha256: 27fdcd0fbf6d068d97d8e16e46185098a6cfb75c55dbcc0fa23eb961a4d616be
---

# Display

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides access to a display or screen for rendering operations.

Unity supports multi-display rendering on the following platforms:

- Desktop platforms (Windows, macOS, and Linux)
- Android (OpenGL ES and Vulkan)
- iOS
- Embedded Linux
- QNX

Some features in the `Display` class only work on some of the supported platforms. For more information about platform compatibility, refer to the individual properties and methods.  
  
Use the `Display` class to operate on the displays and [Camera.targetDisplay](Camera-targetDisplay.md) to set up cameras for rendering to individual displays.  
  
Additional resources: [Camera.targetDisplay](Camera-targetDisplay.md), [Canvas.targetDisplay](Canvas-targetDisplay.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Camera extCam;
    Camera cam;

    void Start()
    {
        // GUI is rendered with last camera.
        // As we want it to end up in the main screen, make sure main camera is the last one drawn.
        extCam.depth = cam.depth - 1;

        cam.SetTargetBuffers(Display.main.colorBuffer, Display.main.depthBuffer);
        extCam.enabled = false;
    }

    void Update()
    {
        if (Display.displays.Length > 1 && !extCam.enabled)
        {
            Display.displays[1].SetRenderingResolution(256, 256);
            extCam.SetTargetBuffers(Display.displays[1].colorBuffer, Display.displays[1].depthBuffer);
        }
        extCam.enabled = Display.displays.Length > 1;
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [activeEditorGameViewTarget](Display-activeEditorGameViewTarget.md) | Get the Editors active GameView display target. |
| [displays](Display-displays.md) | The list of connected displays. |
| [main](Display-main.md) | Main Display. |

### Properties

| Property | Description |
| --- | --- |
| [active](Display-active.md) | Gets the state of the display and returns true if the display is active and false if otherwise. |
| [colorBuffer](Display-colorBuffer.md) | Color RenderBuffer. |
| [depthBuffer](Display-depthBuffer.md) | Depth RenderBuffer. |
| [renderingHeight](Display-renderingHeight.md) | Vertical resolution that the display is rendering at. |
| [renderingWidth](Display-renderingWidth.md) | Horizontal resolution that the display is rendering at in the viewport. |
| [requiresBlitToBackbuffer](Display-requiresBlitToBackbuffer.md) | True when the back buffer requires an intermediate texture to render. |
| [requiresSrgbBlitToBackbuffer](Display-requiresSrgbBlitToBackbuffer.md) | True when doing a blit to the back buffer requires manual color space conversion. |
| [systemHeight](Display-systemHeight.md) | Vertical native display resolution. |
| [systemWidth](Display-systemWidth.md) | Horizontal native display resolution. |

### Public Methods

| Method | Description |
| --- | --- |
| [Activate](Display.Activate.md) | Activates an external display. For example, a secondary monitor connected to the system. |
| [SetParams](Display.SetParams.md) | Windows platforms only. Sets rendering size and position on screen. |
| [SetRenderingResolution](Display.SetRenderingResolution.md) | Sets rendering resolution for the display. |

### Static Methods

| Method | Description |
| --- | --- |
| [RelativeMouseAt](Display.RelativeMouseAt.md) | Query relative mouse coordinates. |

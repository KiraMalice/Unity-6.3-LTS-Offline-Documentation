---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/xr-foveated-rendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/xr-foveated-rendering.html"
source_sha256: 1fd491432585f3d443c1aff5347af1ced1bc1b94bf6ada1d53384385bd9f8497
---

# Foveated rendering

Foveated rendering is an optimization technique in which Unity renders the areas of the display at the periphery of the user’s vision at a lower resolution. It can improve rendering performance with little impact on perceived visual quality.

XR devices apply foveation either at a fixed position on the display or at the point where the user looks, depending on whether the device supports eye tracking. Some devices also support dynamic foveation, which varies the amount of foveation while your application runs. XR platforms differ in how they rasterize the lower-resolution regions, and that difference determines which requirements your project must meet and whether you must change your custom shaders.

| **Topic** | **Description** |
| --- | --- |
| [Introduction to foveated rendering](xr-foveated-rendering-introduction.md) | Learn how foveated rendering works, which modes XR devices support, how dynamic foveation varies the amount of foveation at runtime, and how the rasterization technique affects shaders. |
| [Foveated rendering support reference](xr-foveated-rendering-support.md) | Find the Unity versions, render pipeline, graphics APIs, and hardware that support foveated rendering, and the capabilities a device can report. |
| [Foveated rendering shader compatibility workflow](xr-foveated-rendering-shader-workflow.md) | Follow the tasks that make the custom shaders and shader graphs in your project produce correct results. |
| [Enable and control foveated rendering](xr-foveated-rendering-enable.md) | Enable foveated rendering in your project settings and set the foveated rendering level and mode at runtime. |
| [Adapt custom shaders for foveated rendering](xr-foveated-rendering-custom-shaders.md) | Add the foveated rendering shader library to a custom shader and remap its screen-space coordinates. |
| [Update shader graph effects for foveated rendering](xr-foveated-rendering-shader-graph.md) | Choose a Screen Position node mode, and remap Raw mode coordinates with a Custom Function node. |
| [Foveated rendering shader functions reference](xr-foveated-rendering-shader-functions.md) | Explore the HLSL functions you can use to remap screen-space coordinates in custom shaders. |

## Additional resources

- [Foveated rendering in OpenXR](https://docs.unity3d.com/Packages/com.unity.xr.openxr@1.16/manual/features/foveatedrendering.html)
- [Foveated rendering in Android XR](https://docs.unity3d.com/Packages/com.unity.xr.androidxr-openxr@1.1/manual/features/foveated-rendering.html)
- [Resolution control in XR projects](xr-graphics-resolution-scaling.md)
- [Universal Render Pipeline compatibility in XR](xr-render-pipeline-compatibility.md)

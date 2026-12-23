---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/reduce-rendering-work-on-cpu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/reduce-rendering-work-on-cpu.html"
source_sha256: 635ee72d7c44d91a2c8d57f4d78b17c3d77b98eb0447c16c402cb50542b26ac4
---

# GPU Resident Drawer

To speed up rendering, enable the GPU Resident Drawer so Unity automatically uses the `BatchRendererGroup` API to reduce the number of draw calls.

| **Page** | **Description** |
| --- | --- |
| [Enable the GPU Resident Drawer](gpu-resident-drawer.md) | Automatically use the `BatchRendererGroup` API to use instancing and reduce the number of draw calls. |
| [Make a GameObject compatible with the GPU Resident Drawer](make-object-compatible-gpu-rendering.md) | Include or exclude a GameObject from the GPU Resident Drawer. |

## Additional resources

- [Choose a method for optimizing draw calls](../optimizing-draw-calls-choose-method.md)
- [GPU occlusion culling](gpu-culling.md)
- [Graphics performance fundamentals](https://docs.unity3d.com/Manual/OptimizingGraphicsPerformance.html)

---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/VFXGraph.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/VFXGraph.html"
source_sha256: a9ab937bac20d4c86b67ac9f17fd21f83029e1ab86116c9a57c366257ccbda4f
---

# Visual Effect Graph

The Visual Effect Graph is a package that you can use to create large-scale visual effects for your Unity Project. The Visual Effect Graph simulates particle behavior on the GPU, which allows it to simulate many more particles than the Built-in Particle System. If you want to create visual effects that include a large number of particles and need highly customisable behavior, use the Visual Effect Graph instead of the Built-in Particle System. For information on how to install and use the Visual Effect Graph, see the [getting started guide](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@latest/index.html?subfolder=/manual/GettingStarted.html).

![Example effects made with the Visual Effect Graph.](../../uploads/Main/ParticleSystems-Reactor.png)


Example effects made with the Visual Effect Graph.

| **Topic** | **Description** |
| --- | --- |
| **[VFX Project Settings](class-VFXManager.md)** | Reference for the VFX tab in the Project Settings window that controls Visual Effect Graph settings. |
| **[Visual Effect Graph asset](class-VisualEffectAsset.md)** | Reference for the asset that contains all necessary data to process a visual effect. |
| **[Block Subgraph asset](class-VisualEffectSubgraphBlock.md)** | Reference for a subgraph asset that packages operators and blocks together to use as a single block. |
| **[Operator Subgraph asset](class-VisualEffectSubgraphOperator.md)** | Reference for a subgraph asset that packages operators together to use as a single operator. |
| **[Visual Effect component](class-VisualEffect.md)** | Reference for the component that provides basic controls to configure a Visual Effect instance in a scene. |
| **[Property Binder component](script-VFXPropertyBinder.md)** | Reference for the component that connects scene values to exposed properties for an attached Visual Effect instance. |

## Additional resources

- [Visual Effect Graph package](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@latest)
- [Particle effects](ParticleSystems.md)
- [Lens flares](visual-effects-lens-flares.md)

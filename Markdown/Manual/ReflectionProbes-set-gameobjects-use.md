---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/ReflectionProbes-set-gameobjects-use.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/ReflectionProbes-set-gameobjects-use.html"
source_sha256: d27d87af268319da029fe3fda156b8c91d958e9bd51eccfe673753ac1af8506f
---

# Set GameObjects to use Reflection Probes

To make use of the reflection cubemap, an object must have the **Reflection Probes** option enabled on its [Mesh Renderer](class-MeshRenderer.md) and also be using a shader that supports reflection probes. When the object passes within the volume set by the probe’s **Size** and **Probe Origin** properties, the probe’s cubemap will be applied to the object.

You can also manually set which reflection probe to use for a particular object using the settings on the object’s [Mesh Renderer](class-MeshRenderer.md). To do this, select one of the options for the Mesh Renderer’s **Reflection Probes** property (**Simple**, **Blend Probes** or **Blend Probes and Skybox**) and drag the chosen probe onto its **Anchor Override** property.

See the [Reflection Probes](ReflectionProbes.md) section in the manual for further details about principles and usage.

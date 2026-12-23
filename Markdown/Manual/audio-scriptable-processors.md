---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/audio-scriptable-processors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/audio-scriptable-processors.html"
source_sha256: 30f187dfef8b9d3a1dc6dc86a8a230b0a0b9b0c0c44da626431135122bd82332
---

# Scriptable audio pipeline

The scriptable audio pipeline framework lets you extend the Unity audio engine at specific integration points using Burst-compatible HPC#. The below sections explain what the scriptable audio pipeline is and how you can use it to customize and extend the audio system.

| **Topic** | **Description** |
| --- | --- |
| **[Scriptable processors concepts](audio-scriptable-processors-concepts.md)** | Learn the core concepts required to work with scriptable processors. |
| **[Generators](audio-scriptable-processors-generators.md)** | Learn about generators. |
| **[Root outputs](audio-scriptable-processors-root-outputs.md)** | Learn about root outputs. |
| **[Example: create a generator](audio-scriptable-processors-example-creating-a-generator.md)** | Create a generator and attach it to an audio source. |
| **[Example: create a root output](audio-scriptable-processors-example-creating-a-root-output.md)** | Create a root output and connect it to the Unity audio engine. |

**Note**: The scriptable audio pipeline is not supported on the Web Platform. Attempting to use it in a Web build will trigger a warning.

---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/gpu-instancing-troubleshoot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/gpu-instancing-troubleshoot.html"
source_sha256: b6fc9f92b025d98b14a7e52629c61ddcde6ea5cda88c85f8f99634f69043119f
---

# Troubleshooting GPU instancing

Meshes that have a low number of vertices can’t be processed efficiently using GPU instancing because the GPU can’t distribute the work in a way that fully uses the GPU’s resources. This processing inefficiency can have a detrimental effect on performance. The threshold at which inefficiencies begin depends on the GPU, but as a general rule, don’t use GPU instancing for meshes that have fewer than 256 vertices.

If you want to render a mesh with a low number of vertices many times, best practice is to create a single buffer that contains all the mesh information and use that to draw the meshes.

## Additional resources

- [Make materials incompatible with the SRP Batcher in URP](SRPBatcher-Incompatible.md)

---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/combining-meshes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/combining-meshes.html"
source_sha256: a7226d46408879e187c3b8c1cccd6cfa7b128d2ce158547149ca647a14478469
---

# Combine meshes manually

You can manually combine multiple meshes into a single mesh as a [draw call optimization](optimizing-draw-calls.md) technique. Unity renders the combined mesh in a single draw call instead of one draw call per mesh. This technique can be a good alternative to [draw call batching](DrawCallBatching.md) in cases where the meshes are close together and don’t move relative to one another. For example, for a static cupboard with lots of drawers, it makes sense to combine everything into a single mesh.

**Warning**: Unity can’t individually cull meshes you combine. This means that if one part of a combined mesh is onscreen, Unity draws the entire combined mesh. If the meshes are static and you want Unity to individually cull them, use [static batching](DrawCallBatching-Enable.md) instead.

There are two main ways to combine meshes:

- In your asset generation tool while authoring the mesh.
- In Unity using [Mesh.CombineMeshes](../ScriptReference/Mesh.CombineMeshes.md).

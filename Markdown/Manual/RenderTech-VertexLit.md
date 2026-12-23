---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/RenderTech-VertexLit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/RenderTech-VertexLit.html"
source_sha256: d28392b1fd0fd6b1c306c22bbd976aff5444acadf720561fa6d9064dd350619d
---

# Legacy Vertex Lit rendering path in the Built-In Render Pipeline

This page describes details of the Vertex Lit [rendering path](RenderingPaths.md) in Unity’s Built-in Render Pipeline.

The Vertex Lit path generally renders each object in one pass, with lighting from all lights calculated for each vertex.

It’s the fastest rendering path and has the widest hardware support.

Since all lighting is calculated at the vertex level, this rendering path does not support most per-pixel effects: shadows, normal mapping, light cookies, and highly detailed specular highlights are not supported.

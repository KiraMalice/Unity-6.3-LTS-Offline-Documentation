---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderingPath.DeferredShading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderingPath.DeferredShading.html"
source_sha256: 204912c9125acd8675087cfbfac3b6a2ef35df438150303dc41ae2c04749d76d
---

# [RenderingPath](RenderingPath.md).DeferredShading

## Declaration

```csharp

```

### Description

Deferred Shading.

This is a standard deferred shading path, that renders Scene information
into G-Buffers using multiple render targets, and computes lighting afterwards.  
  
Due to use of multiple render targets, it requires GPU with MRT support.  
  
Note: Deferred rendering is not compatible with orthographic camera projection.

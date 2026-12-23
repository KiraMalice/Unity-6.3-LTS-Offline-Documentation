---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-onBeforeRender.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-onBeforeRender.html"
source_sha256: 3617b59a197b52c29446b2e8797be07db14e9bcccfb0e2027972e98aba4226e2
---

# [Application](Application.md).onBeforeRender

## Declaration

```csharp

```

### Description

An event that is invoked every frame, on all platforms, immediately before rendering.

This callback runs as part of the frame loop on VR and non-VR platforms. It's commonly used for VR to sample input with minimal latency before rendering, but you can use it for any work that must run just before a frame is rendered.  
  
Any work performed within this callback increases the latency between sampling input and rendering to the device. Keep the amount of work done in this callback to a minimum.

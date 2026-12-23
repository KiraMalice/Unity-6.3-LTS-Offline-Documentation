---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.InvokeOnRenderObjectCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.InvokeOnRenderObjectCallback.html"
source_sha256: 30725f61d64d2e13e8203de7dd015d920397283f4aaf80e8d515b40ddd548e79
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).InvokeOnRenderObjectCallback

## Declaration

```csharp
public void InvokeOnRenderObjectCallback();
```

### Description

Schedules an invocation of the OnRenderObject callback for MonoBehaviour scripts.

This method triggers [MonoBehaviour.OnRenderObject](MonoBehaviour.OnRenderObject.md). Call this function to issue the OnRenderObject callback from your render pipeline. You should typically call this function after the Camera renders the Scene but before adding post-processing.

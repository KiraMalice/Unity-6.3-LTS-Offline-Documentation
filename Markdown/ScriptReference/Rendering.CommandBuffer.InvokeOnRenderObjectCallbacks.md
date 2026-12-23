---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.InvokeOnRenderObjectCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.InvokeOnRenderObjectCallbacks.html"
source_sha256: 0b43a8db10e405ad7f77fb1dc40c5210f707370acffa1114ff0b22211d98c5b9
---

# [CommandBuffer](Rendering.CommandBuffer.md).InvokeOnRenderObjectCallbacks

## Declaration

```csharp
public void InvokeOnRenderObjectCallbacks();
```

### Description

Schedules an invocation of the OnRenderObject callback for MonoBehaviour scripts.

This method triggers [MonoBehaviour.OnRenderObject](MonoBehaviour.OnRenderObject.md). Call this function to issue the OnRenderObject callback from your render pipeline. You should typically call this function after the Camera renders the Scene but before adding post-processing.
This command is essentially the same to [ScriptableRenderContext.InvokeOnRenderObjectCallback](Rendering.ScriptableRenderContext.InvokeOnRenderObjectCallback.md).

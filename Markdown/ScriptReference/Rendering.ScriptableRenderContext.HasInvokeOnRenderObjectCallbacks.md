---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.HasInvokeOnRenderObjectCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.HasInvokeOnRenderObjectCallbacks.html"
source_sha256: 1f8cd23a108cee327b792ce4e7740f9fcaf8963e8273849a95b7ae3e6066792e
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).HasInvokeOnRenderObjectCallbacks

## Declaration

```csharp
public bool HasInvokeOnRenderObjectCallbacks();
```

### Returns

**bool**
True if there are OnRenderObject callbacks false if none.

### Description

Check if any objects in the scene have OnRenderObject callbacks registered.

You can use this function to check if InvokeOnRenderObjectCallback will actually call any callbacks. This can be usefull to avoid calling InvokeOnRenderObjectCallback. It als means no arbitrary code will run in the callbacks that could change graphics state. This can help your renderpipeline to avoid doing unececarry graphics state changes before/after the callbacks.

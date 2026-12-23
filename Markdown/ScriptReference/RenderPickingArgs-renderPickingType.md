---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingArgs-renderPickingType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingArgs-renderPickingType.html"
source_sha256: e73c3b11f0bc2645ff5993199983d52eafdfd4b003b1d4448c6ebae200cd4d00
---

# [RenderPickingArgs](RenderPickingArgs.md).renderPickingType

## Declaration

```csharp
public RenderPickingType renderPickingType;
```

### Description

Specifies the type of the current picking rendering the callback is invoked with.

Unity picking rendering is categorized into two types that have two different purposes. Your rendering must adhere to this type specification. Those types are:

- [RenderPickingType.RenderFromIgnoreSet](RenderPickingType.RenderFromIgnoreSet.md): Render from an ignore set, also known as an exclusion set, of GameObjects. This is the main rendering mode. You must render all your custom geometries, except for those whose representing GameObjects are in the ignore set. You can query this information with [RenderObjectSetContained](RenderPickingArgs.RenderObjectSetContained.md).
- [RenderPickingType.RenderFromFilterSet](RenderPickingType.RenderFromFilterSet.md): Render from a filter set, also known as an inclusion set, of GameObjects. Unity uses this rendering mode to verify that a GameObject is still pickable under a new mouse click position. You must only render custom geometries whose representing GameObjects are in the filter set. You can query this information with [RenderObjectSetContained](RenderPickingArgs.RenderObjectSetContained.md).

Additional resources: [RenderObjectSetContains](RenderPickingArgs.RenderObjectSetContains.md).

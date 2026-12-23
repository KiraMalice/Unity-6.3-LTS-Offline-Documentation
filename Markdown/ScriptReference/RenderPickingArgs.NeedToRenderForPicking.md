---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingArgs.NeedToRenderForPicking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingArgs.NeedToRenderForPicking.html"
source_sha256: 5b162ecdd26caaba36b574da1462defbe712f22702b7d7d283ddb9852da3870f
---

# [RenderPickingArgs](RenderPickingArgs.md).NeedToRenderForPicking

## Declaration

```csharp
public bool NeedToRenderForPicking(GameObject go);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The GameObject to test. |

### Returns

**bool**
True if the GameObject should be rendered.

### Description

Checks whether a GameObject should be rendered in the current render picking callback.

`RenderPickingArgs.NeedToRenderForPicking` is similar to [RenderObjectSetContains](RenderPickingArgs.RenderObjectSetContains.md). This method checks whether a GameObject should be rendered or not.  
  
If the current [renderPickingType](RenderPickingArgs-renderPickingType.md) is [RenderPickingType.RenderFromIgnoreSet](RenderPickingType.RenderFromIgnoreSet.md), this method returns true if the given `go` is not contained in the ignore set. Otherwise, this method returns true if the given `go` is contained in the filter set.  
  
Notice that for the [RenderPickingType.RenderFromIgnoreSet](RenderPickingType.RenderFromIgnoreSet.md) type, this method returns true for all GameObjects if it is not contained in the ignore set. However, you are only required to handle the rendering of the custom geometries your callback is set to render.

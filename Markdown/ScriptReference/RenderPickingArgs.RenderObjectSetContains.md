---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingArgs.RenderObjectSetContains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingArgs.RenderObjectSetContains.html"
source_sha256: 05d825498058a51a46724dd40ddb257cdbff907277ed83d329d28c1d84e5e2ae
---

# [RenderPickingArgs](RenderPickingArgs.md).RenderObjectSetContains

## Declaration

```csharp
public bool RenderObjectSetContains(GameObject go);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The GameObject to test. |

### Returns

**bool**
True if the GameObject is in either the ignore set or the filter set depending on [renderPickingType](RenderPickingArgs-renderPickingType.md).

### Description

The function tests whether a GameObject is in the [RenderPickingArgs.renderObjectSet](RenderPickingArgs-renderObjectSet.md).

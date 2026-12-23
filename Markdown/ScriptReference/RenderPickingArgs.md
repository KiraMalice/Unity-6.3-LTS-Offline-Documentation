---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderPickingArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderPickingArgs.html"
source_sha256: d5ac5bdf19972212f08fb029912683fbd6fb87c0ce44cc9e54d7ed6ffc393e1f
---

# RenderPickingArgs

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Provides information about what is expected to render during the current picking rendering callback.

### Properties

| Property | Description |
| --- | --- |
| [pickingIndex](RenderPickingArgs-pickingIndex.md) | Specifies the picking index value that the first pickable object uses to write to the picking render texture. |
| [renderObjectSet](RenderPickingArgs-renderObjectSet.md) | A set of GameObjects to check and determine what this callback is expected to render. |
| [renderPickingType](RenderPickingArgs-renderPickingType.md) | Specifies the type of the current picking rendering the callback is invoked with. |

### Public Methods

| Method | Description |
| --- | --- |
| [NeedToRenderForPicking](RenderPickingArgs.NeedToRenderForPicking.md) | Checks whether a GameObject should be rendered in the current render picking callback. |
| [RenderObjectSetContains](RenderPickingArgs.RenderObjectSetContains.md) | The function tests whether a GameObject is in the RenderPickingArgs.renderObjectSet. |

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-usesLoadStoreActions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-usesLoadStoreActions.html"
source_sha256: df209898d0e448c0bd563d3ac41f594ec29a474850a49fc84e38e01fcad1ae8b
---

# [SystemInfo](SystemInfo.md).usesLoadStoreActions

## Declaration

```csharp
public static bool usesLoadStoreActions;
```

### Description

True if the Graphics API takes [RenderBufferLoadAction](Rendering.RenderBufferLoadAction.md) and [RenderBufferStoreAction](Rendering.RenderBufferStoreAction.md) into account, false if otherwise.

Use this property to check if [RenderBufferLoadAction.DontCare](Rendering.RenderBufferLoadAction.DontCare.md) or [RenderBufferStoreAction.DontCare](Rendering.RenderBufferStoreAction.DontCare.md) could result in actually discarding RT contents. For example, if you render with non-fullscreen ViewPort, you do not want to discard RT contents. Note that some Unity API can use [RenderBufferLoadAction.Clear](Rendering.RenderBufferLoadAction.Clear.md) to clear a RenderTexture even if the Graphics API does not support [RenderBufferLoadAction.Clear](Rendering.RenderBufferLoadAction.Clear.md) directly. In this case, Unity issues the normal Clear call.

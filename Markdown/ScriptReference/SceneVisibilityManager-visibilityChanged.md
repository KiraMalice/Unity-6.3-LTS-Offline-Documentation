---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager-visibilityChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager-visibilityChanged.html"
source_sha256: 691b184abfe56ab4c8494d0a0c59e2c0603ac8e46cf5642a350fa7e607f29891
---

# [SceneVisibilityManager](SceneVisibilityManager.md).visibilityChanged

## Declaration

```csharp

```

### Description

The event raised whenever the visibility of a GameObject changes.

For performance reasons, this event is not raised for every visibility operation.
For example, if you select multiple GameObjects and hide them all at once, the event will be raised only once.

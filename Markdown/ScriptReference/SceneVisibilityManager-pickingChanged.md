---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneVisibilityManager-pickingChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneVisibilityManager-pickingChanged.html"
source_sha256: 4e61b8f5042f4470f5f381c5b21190356d8b33b8a5c1bd0dbfe4a145928b8b1d
---

# [SceneVisibilityManager](SceneVisibilityManager.md).pickingChanged

## Declaration

```csharp

```

### Description

The event raised whenever the picking state of a GameObject changes.

For performance reasons, this event is not raised for every picking operation.
For example, if you select multiple GameObjects and disable picking on them all at once, the event will be raised only once.

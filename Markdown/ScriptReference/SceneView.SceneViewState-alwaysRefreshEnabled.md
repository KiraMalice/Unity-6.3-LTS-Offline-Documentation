---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.SceneViewState-alwaysRefreshEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.SceneViewState-alwaysRefreshEnabled.html"
source_sha256: e30ccf15f5fa17b38b9a2f275e30995b3f6033ffd1bb68ff51998eae8eb2192d
---

# [SceneView.SceneViewState](SceneView.SceneViewState.md).alwaysRefreshEnabled

## Declaration

```csharp
public bool alwaysRefreshEnabled;
```

### Description

Whether to redraw [SceneView](SceneView.md) at a fixed interval.

Use this property to preview effects in the [SceneView](SceneView.md) that are animated or dependent on the time uniform of a shader. This property affects Materials that are animated: if enabled, these Materials render with animation; if disabled, they render without animation.

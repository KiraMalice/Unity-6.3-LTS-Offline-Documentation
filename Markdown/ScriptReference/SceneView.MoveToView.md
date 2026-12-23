---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.MoveToView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.MoveToView.html"
source_sha256: a7fa4a2068bd5189bb0459496c7a697406090b7d95594e84441a99b8d09e07f0
---

# [SceneView](SceneView.md).MoveToView

## Declaration

```csharp
public void MoveToView();
```

## Declaration

```csharp
public void MoveToView(Transform target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | A transform to place at the scene [pivot](SceneView-pivot.md). |

### Description

Transforms all selected object to the scene [pivot](SceneView-pivot.md).

If no argument is passed, each selected object is moved to the [pivot](SceneView-pivot.md) point, keeping their relative spacing.

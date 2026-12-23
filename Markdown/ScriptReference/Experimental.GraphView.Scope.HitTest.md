---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Scope.HitTest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Scope.HitTest.html"
source_sha256: 879f36c839f54dcfefa9c721744abfa8b402528778c03f8474a720fa8ed403ff
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Scope](Experimental.GraphView.Scope.md).HitTest

## Declaration

```csharp
public bool HitTest(Vector2 localPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPoint | The point in local coordinates. |

### Returns

**bool**
Returns true if the point is within the selectable area of the Scope. Returns false otherwise.

### Description

Determines whether the specified point is within the selectable area of the Scope.

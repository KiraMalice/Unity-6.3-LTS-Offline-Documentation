---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Port.ContainsPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Port.ContainsPoint.html"
source_sha256: 30111bd9f44f9c74cb82181f43e67816bf4927487762f0f4e9ec906fbf641436
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Port](Experimental.GraphView.Port.md).ContainsPoint

## Declaration

```csharp
public bool ContainsPoint(Vector2 localPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| localPoint | The point. |

### Returns

**bool**
True if the point is over the port.

### Description

Check if point is on top of port. Used for selection and hover.

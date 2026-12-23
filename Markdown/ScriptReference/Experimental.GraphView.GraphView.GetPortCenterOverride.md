---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.GetPortCenterOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.GetPortCenterOverride.html"
source_sha256: fa7cf1b22efba135472bfc04c1e6e10b257173ac7879923e20ac145a5681b365
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).GetPortCenterOverride

## Declaration

```csharp
public bool GetPortCenterOverride(Experimental.GraphView.Port port,
out Vector2 overriddenPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| port | The specific port. |
| overriddenPosition | The overridden position, if the port is overridden. Set to Vector2.zero otherwise. |

### Returns

**bool**
Returns true if the port center is overridden, false otherwise.

### Description

Gets another location for a specific port and checks if the port has an overridden position.

Used when nodes are hidden and edges redirect elsewhere.

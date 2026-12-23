---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.PlacematContainer.GetPortCenterOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.PlacematContainer.GetPortCenterOverride.html"
source_sha256: 75bf0947298fb131835b584f3a99e6b4b065ca775447f8e84ca466fdabeac536
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PlacematContainer](Experimental.GraphView.PlacematContainer.md).GetPortCenterOverride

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
Returns true if the port center is overridden. Returns false otherwise

### Description

Gets another location for a specific port and checks if the port has an overridden position.

Use this method for when nodes are hidden by a collapsed placemat and the edges redirect elsewhere.

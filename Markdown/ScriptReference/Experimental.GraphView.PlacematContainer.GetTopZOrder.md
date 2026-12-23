---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.PlacematContainer.GetTopZOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.PlacematContainer.GetTopZOrder.html"
source_sha256: 46e2802d09e15ddcedbc62200b3ffd973976a84df86aa7df4c0411b22d1a8828
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PlacematContainer](Experimental.GraphView.PlacematContainer.md).GetTopZOrder

## Declaration

```csharp
public int GetTopZOrder();
```

### Returns

**int**
Returns a ZOrder value.

### Description

Retrieves the ZOrder value greater than the top-most placemat. For example, if the top-most placemat has a ZOrder value of 10, this method returns 11.

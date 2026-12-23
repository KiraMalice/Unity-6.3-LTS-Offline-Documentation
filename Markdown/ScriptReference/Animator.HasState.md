---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.HasState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.HasState.html"
source_sha256: 2ecf8ff50f53b706a8333effb5e61f949c12820b5c2a6883a2d18f1477763fa3
---

# [Animator](Animator.md).HasState

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public bool HasState(int layerIndex,
int stateID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |
| stateID | The state ID. |

### Returns

**bool**
True if the state exists in this layer, false otherwise.

### Description

Returns true if the state exists in this layer, false otherwise.

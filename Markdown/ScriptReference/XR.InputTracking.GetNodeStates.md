---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputTracking.GetNodeStates.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputTracking.GetNodeStates.html"
source_sha256: ab298543e01740d6d551e256ad0ea7a44594864577cd39a27580b91e84b6afca
---

# [InputTracking](XR.InputTracking.md).GetNodeStates

## Declaration

```csharp
public static void GetNodeStates(List<XRNodeState> nodeStates);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nodeStates | A list that is populated with [XRNodeState](XR.XRNodeState.md) objects. |

### Description

Describes all currently connected XRNodes and provides available tracking states for each.

Use this method to acquire all the currently available XR input Nodes, as an alternative to handling the node events [InputTracking.nodeAdded](XR.InputTracking-nodeAdded.md) and [InputTracking.nodeRemoved](XR.InputTracking-nodeRemoved.md). The contents of `nodeStates` list will be cleared and replaced with fresh data.  
Not all XR platforms provide complete tracking data. Use the methods [XRNodeState.TryGetPosition](XR.XRNodeState.TryGetPosition.md), [XRNodeState.TryGetRotation](XR.XRNodeState.TryGetRotation.md), etc. to read the data if it's available.

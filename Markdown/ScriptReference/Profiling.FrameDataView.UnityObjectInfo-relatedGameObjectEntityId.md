---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.UnityObjectInfo-relatedGameObjectEntityId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.UnityObjectInfo-relatedGameObjectEntityId.html"
source_sha256: 850ffd5611093fc9220e4f9386fbfaaca6f8b0e4b18af8808bf70a61e10eadca
---

# [FrameDataView.UnityObjectInfo](Profiling.FrameDataView.UnityObjectInfo.md).relatedGameObjectEntityId

## Declaration

```csharp
public EntityId relatedGameObjectEntityId;
```

### Description

The EntityId of a related Unity Object.

Stores the EntityId of a related Unity Object. You can use this to find the name of a related Unity Object if the Profiler didn't capture the name of the current Unity Object. Components might not have a defined name when a Scene loads, but the name will always evaluate to the same as the GameObject that the Component is assigned to. If the *relatedEntityId* isn't zero, then use the FrameData.GetUnityObjectInfo function to see more information about the related Unity Object.

---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.FrameDataView.UnityObjectInfo-relatedGameObjectInstanceId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.FrameDataView.UnityObjectInfo-relatedGameObjectInstanceId.html"
source_sha256: 24cd8b67b199df017f9df0c84738c29acf107ecd854bedbe1119f696b68f87a2
---

**Method group is Obsolete**

# [FrameDataView.UnityObjectInfo](Profiling.FrameDataView.UnityObjectInfo.md).relatedGameObjectInstanceId

## Declaration

```csharp
Obsolete 

public int relatedGameObjectInstanceId;
```

### Description

The instance ID of a related Unity Object.

Stores the ID of a related Unity Object. You can use this to find the name of a related Unity Object if the Profiler didn't capture the name of the current Unity Object. Components might not have a defined name when a Scene loads, but the name will always evaluate to the same as the GameObject that the Component is assigned to. If the *relatedInstanceId* isn't zero, then use the FrameData.GetUnityObjectInfo function to see more information about the related Unity Object.

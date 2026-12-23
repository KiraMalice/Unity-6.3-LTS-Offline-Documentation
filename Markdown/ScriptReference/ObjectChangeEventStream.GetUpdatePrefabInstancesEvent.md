---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetUpdatePrefabInstancesEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetUpdatePrefabInstancesEvent.html"
source_sha256: e572536e17dbf2d8669b9dd2f0298c1b55a06ebfead9446a79706b1bdec246fa
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetUpdatePrefabInstancesEvent

## Declaration

```csharp
public void GetUpdatePrefabInstancesEvent(int eventIdx,
out UpdatePrefabInstancesEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [UpdatePrefabInstancesEventArgs](UpdatePrefabInstancesEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.

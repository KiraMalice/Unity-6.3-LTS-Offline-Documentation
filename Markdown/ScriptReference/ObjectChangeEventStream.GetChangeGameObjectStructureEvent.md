---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetChangeGameObjectStructureEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetChangeGameObjectStructureEvent.html"
source_sha256: 5916f42279c58b280b3288200baf863432081396655bfe3081dad78150f9a783
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetChangeGameObjectStructureEvent

## Declaration

```csharp
public void GetChangeGameObjectStructureEvent(int eventIdx,
out ChangeGameObjectStructureEventArgs data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event to get the data for. |
| data | The data associated with the event. |

### Description

Retrieves the event data at the given index as a [ChangeGameObjectStructureEventArgs](ChangeGameObjectStructureEventArgs.md). Throws an exception if the event type requested does not match the event stored in the stream.
